# クリンゴン語 音声認識モデル

**R27・v2.0.0** は、話したクリンゴン語をオフラインで文字にします。あいさつも長めの文も同じ認識器を使います。入力は音声だけで、答えの文を先に与える必要はありません。

[English](README.md) ・ [v2.0.0をダウンロード](https://github.com/arumenoy/klingon-speech-recognition-models/releases/tag/v2.0.0) ・ [学習方法と検査結果](MODEL_CARD.md) ・ [入出力仕様](INFERENCE.md) ・ [利用条件](LICENSE.md)

音声と正解文を丁寧に整理して届けてくださった方に感謝します。今回の追加学習では、その肉声を使いました。提供された録音と正解文の一覧は公開していません。

## ひとこと翻訳で試す

[Android版](https://play.google.com/store/apps/details?id=jp.co.inazuma.hitokoto.alien&hl=ja) と [Windows x64版](https://inazuma7.itch.io/hitokoto-translate-klingon) は、聞き取りから翻訳、読み上げまでオフラインで動作します。まずは **Qapla'!** や **tlhIngan maH!** を話してみてください。R27の搭載版はAndroid 1.3.7とWindows 0.1.6です。ストアの配信状況によっては旧版が表示されます。

アプリと同じ辞書処理や自動言語判定を使うには、[Windows版の組み込み手順](WINDOWS-ja.md) と [呼び出しサンプル](recognize_windows.py) をご覧ください。アプリにモデルを同梱しています。

## モデルだけで手元のWAVを認識する

1. [klingon-asr-models-v2.0.0.zip](https://github.com/arumenoy/klingon-speech-recognition-models/releases/download/v2.0.0/klingon-asr-models-v2.0.0.zip) を取得し、[SHA256SUMS.txt](https://github.com/arumenoy/klingon-speech-recognition-models/releases/download/v2.0.0/SHA256SUMS.txt) と照合します。
2. 新しいフォルダーに展開します。リリースZIPの `models/` にONNXファイルが4個入っています。GitHubのソースコード用ZIPには重みは含まれません。
3. 16kHz・モノラル・16ビットの非圧縮WAVを用意し、展開先でPython 3.11以降を使って実行します。

```sh
python -m pip install numpy onnxruntime kaldi-native-fbank
python recognize_onnx.py --audio your-utterance.wav
```

[単体サンプル](recognize_onnx.py) は各時刻で最も高い得点の文字を選びます。アプリは言語モデルと辞書で候補を比較するため、結果が異なることがあります。無音では空行を出力します。30秒を超える録音は、発話の切れ目で分割してください。

## v1.0.0からの変更

722次元の特徴量と28種類の出力記号は共通です。`reader.onnx` を1つ読み込み、従来の発音別モデルと切り替え設定は外してください。語の区切りの処理は [入出力仕様の第7節](INFERENCE.md#7-optional-dictionary-and-application-style-selection) に記載しています。以前の構成が必要な場合は [v1.0.0](https://github.com/arumenoy/klingon-speech-recognition-models/releases/tag/v1.0.0) を利用できます。

同じ話者の録音を4分割し、検査対象を学習から外して比較すると、完全一致は32本中4本から12本になりました。特に4語以上の発話が改善しました。短い発話の単語誤り数は同じで、文字誤り数は少し増えています。初めて聞く人の声への精度はまだ分かりません。

新しい読取りモデルの追加部分は、個人での試用や非営利の音声認識研究向けです。既存の構成要素の利用条件は維持しています。

[各ファイルの利用条件](LICENSE.md) ・ [出典](ATTRIBUTION.md)。本プロジェクトは非公式で、Star Trekやクリンゴン語の権利者による公認・推奨を受けたものではありません。アプリ本体のソース、翻訳・音声合成モデル、私的な録音や学習用の正解文は配布対象に含めていません。
