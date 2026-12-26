"""Run a single R27 CTC reader on one local, mono 16 kHz PCM16 WAV.

Use the extracted v2.0.0 model ZIP. The app also scores word and language
candidates. This short example performs greedy decoding only.
"""
import argparse
import hashlib
import json
from pathlib import Path
import wave
import numpy as np
import onnxruntime as ort
import kaldi_native_fbank as knf

opt=ort.SessionOptions();opt.intra_op_num_threads=2;opt.inter_op_num_threads=1
opt.add_session_config_entry('session.intra_op.allow_spinning','0')
opt.add_session_config_entry('session.inter_op.allow_spinning','0')

def trimmed(pcm):
    levels=np.sqrt(np.mean(pcm[:len(pcm)//160*160].reshape(-1,160).astype('d')**2,axis=1))
    active=np.flatnonzero(levels>=max(45,levels.max(initial=0)*.035))
    if not len(active):return np.zeros(0,'int16')
    return pcm[max(0,(active[0]-3)*160):min(len(pcm),(active[-1]+4)*160)]

def filterbank(pcm,phones):
    opts=knf.FbankOptions();opts.frame_opts.samp_freq=16000;opts.frame_opts.dither=0
    opts.frame_opts.window_type='povey' if phones else 'hamming'
    opts.frame_opts.snip_edges=not phones;opts.mel_opts.num_bins=80
    opts.mel_opts.low_freq=20;opts.mel_opts.high_freq=-400 if phones else 0
    x=pcm.astype('f')
    if phones:x=np.pad(x/32768,(1440,1920))
    bank=knf.OnlineFbank(opts);bank.accept_waveform(16000,x.tolist());bank.input_finished()
    return np.array([bank.get_frame(i) for i in range(bank.num_frames_ready)],dtype='f')

def features(pcm,sessions):
    pcm=trimmed(pcm);assert len(pcm)>=400
    f=filterbank(pcm,False);m=len(f);n=(m+5)//6
    ix=np.clip(np.arange(n)[:,None]*6+np.arange(7)[None,:]-3,0,m-1)
    l=f[ix].reshape(n,560)
    meta=sessions['sensevoice-prefix.onnx'].get_modelmeta().custom_metadata_map
    l=(l+np.fromstring(meta['neg_mean'],sep=',',dtype='f'))*np.fromstring(meta['inv_stddev'],sep=',',dtype='f')
    h=sessions['sensevoice-prefix.onnx'].run(None,{'x':l[None], 'x_length':np.array([n],'int32'),
        'language':np.array([0],'int32'),'text_norm':np.array([14],'int32')})[0][0,4:]
    assert h.shape==(n,512)
    zf=filterbank(pcm,True)
    z=sessions['zipa.onnx'].run(None,{'x':zf[None],'x_lens':np.array([len(zf)],'int64')})[0][0].astype('d')
    r=np.exp(z-z.max(axis=1,keepdims=True));r=np.sqrt(r/r.sum(axis=1,keepdims=True))
    x=np.zeros((3*n,722),'f')
    for i in range(n):
        hidden=h[i].astype('d');hidden=hidden/np.sqrt(np.mean(hidden**2)+1e-6)
        for phase in range(3):
            row=x[3*i+phase];row[:512]=hidden
            row[512:592]=.25*l[i,(1+2*phase)*80:(2+2*phase)*80]
            row[592+phase]=1
            mel_index=max(0,min(m-1,6*i-2+2*phase));pos=(mel_index*.01+.0125+.045)/.02
            left=max(0,min(len(r)-1,int(np.floor(pos))));right=min(len(r)-1,left+1);mix=max(0,min(1,pos-left))
            row[595:]=(1-mix)*r[left]+mix*r[right]
    return x.astype('f2').astype('f')

def greedy(logits, symbols):
    result=[];previous=-1
    for value in logits.argmax(axis=-1):
        value=int(value)
        if value and value!=previous:result.append(value)
        previous=value
    return ' '.join(''.join(symbols[i] for i in result).split())

def recognize(root, audio):
    with wave.open(str(audio), "rb") as source:
        if (source.getnchannels(), source.getframerate(), source.getsampwidth(), source.getcomptype()) != (1,16000,2,"NONE"):
            raise ValueError("Expected mono, 16000 Hz, uncompressed 16-bit WAV")
        n = source.getnframes()
        if not 400 <= n <= 480000:
            raise ValueError("Use one utterance between 25 ms and 30 seconds")
        pcm = np.frombuffer(source.readframes(n), dtype="<i2")
        if len(pcm) != n:
            raise ValueError("Incomplete WAV")
    if len(trimmed(pcm)) < 400:
        return ""
    manifest = json.loads((root/"model-manifest.json").read_text(encoding="utf-8-sig"))
    if manifest["model_revision"] != "R27":
        raise ValueError("Extract the complete R27 model archive")
    tokens = json.loads((root/"tokens.json").read_text(encoding="utf-8-sig"))
    sessions = {}
    for name in ("sensevoice-prefix.onnx", "zipa.onnx", "reader.onnx"):
        path = root/"models"/name
        with path.open("rb") as f:
            if hashlib.file_digest(f, "sha256").hexdigest() != manifest["models"][name]["sha256"]:
                raise ValueError("Unexpected model file " + name)
        sessions[name] = ort.InferenceSession(str(path), sess_options=opt, providers=["CPUExecutionProvider"])
    x = features(pcm, sessions)
    scores = sessions["reader.onnx"].run(None, {"frames":x[None]})[0][0]
    if scores.shape != (len(x),28) or not np.isfinite(scores).all():
        raise ValueError("Unexpected reader output")
    return greedy(scores, tokens["ctc_symbols"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio", required=True, type=Path)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent, help="Extracted ZIP folder")
    args = parser.parse_args()
    try:
        print(recognize(args.root, args.audio))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
