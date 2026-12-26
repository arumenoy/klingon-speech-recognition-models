# Klingon Speech Recognition Models

**R27 · v2.0.0** converts spoken Klingon to written Klingon on your own computer. The same reader is used for a greeting and a longer sentence. The recognizer takes audio alone, without an expected phrase.

[日本語](README-ja.md) · [Download v2.0.0](https://github.com/arumenoy/klingon-speech-recognition-models/releases/tag/v2.0.0) · [Model card and evaluation](MODEL_CARD.md) · [Inference](INFERENCE.md) · [Licenses](LICENSE.md)

Thank you to the speaker who shared carefully labeled recordings. This update uses that human speech for supervised training. The recordings and the corresponding transcript list remain private.

## Try the translator

[Hitokoto Translate Klingon on Android](https://play.google.com/store/apps/details?id=jp.co.inazuma.hitokoto.alien&hl=en) and [Windows x64](https://inazuma7.itch.io/hitokoto-translate-klingon) offer offline translation and speech playback. Try saying **Qapla'!** or **tlhIngan maH!** The R27 builds are Android 1.3.7 and Windows 0.1.6. Check the version on your device as store availability may vary.

For the application's full decoder and language detection, follow the [Windows integration guide](WINDOWS.md) and use [recognize_windows.py](recognize_windows.py). The Windows application includes its own models.

## Try your own WAV with the model archive

1. Download [klingon-asr-models-v2.0.0.zip](https://github.com/arumenoy/klingon-speech-recognition-models/releases/download/v2.0.0/klingon-asr-models-v2.0.0.zip) and check the SHA-256 against [SHA256SUMS.txt](https://github.com/arumenoy/klingon-speech-recognition-models/releases/download/v2.0.0/SHA256SUMS.txt).
2. Extract into a new directory. The four ONNX networks are in `models/`. This Git repository contains the sample and specifications. Model weights are in the release ZIP.
3. Record a short, uncompressed mono WAV at 16 kHz with 16-bit samples. With Python 3.11 or later, run these commands from the extracted directory.

```sh
python -m pip install numpy onnxruntime kaldi-native-fbank
python recognize_onnx.py --audio your-utterance.wav
```

The [sample](recognize_onnx.py) runs locally using greedy CTC decoding. The applications also rescore candidates with a language model and a lexicon. Their output can differ from the sample. Silence produces an empty line. Split recordings over 30 seconds at pauses before use.

## Upgrading from v1.0.0

Keep the same 722-dimensional feature input and 28-symbol CTC vocabulary. Load `reader.onnx` once. Remove the previous alternate reader, its margin file and the selection step. See [section 7 of the inference guide](INFERENCE.md#7-optional-dictionary-and-application-style-selection) for changes to word boundaries. Integrations that require both readers can still download [v1.0.0](https://github.com/arumenoy/klingon-speech-recognition-models/releases/tag/v1.0.0).

In a four-fold check with one contributor, exact matches increased from 4 to 12 of 32 held-out utterances. The strongest gains were on utterances of four or more words. Short-utterance word errors were unchanged and character errors rose slightly. These results do not estimate recognition for a different speaker.

The new reader adaptation is available for personal testing and noncommercial speech recognition research. The original components retain their existing terms.

See [component terms](LICENSE.md) and [source credits](ATTRIBUTION.md). This independent, unofficial project has no affiliation with or endorsement from the owners of Star Trek or Klingon. Application source, speech synthesis, translation models, private audio and training transcripts are outside this model release.
