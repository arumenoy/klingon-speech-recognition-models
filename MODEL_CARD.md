# R27 model card · v2.0.0

## Intended use

Klingon speech recognition for language experiments and entertainment. Input is a single 16 kHz mono utterance. The model predicts text in case-sensitive Klingon Latin spelling. Short words, pauses, glottal stops and unfamiliar pronunciations can cause mistakes. Check important translations with a speaker.

The two fixed acoustic encoders supply different features from the same utterance. A single CTC reader receives their combined 722-dimensional frames and predicts 28 output classes. The application compares alternatives using a character language model and dictionary. R27 removes the previous choice between two acoustic readers. See [inference details](INFERENCE.md) and [the model manifest](model-manifest.json).

## What changed in training

The starting point was the standard reader in [v1.0.0](https://github.com/arumenoy/klingon-speech-recognition-models/releases/tag/v1.0.0). Its earlier training includes human and synthesized sources listed in [attribution](ATTRIBUTION.md). Only the newly contributed human recordings were added in this round. No contributed synthetic speech was used. No voice synthesis model was trained.

One contributor provided 35 human recordings. The final reader used 34 of them, about 197 seconds. Splitting at pauses yielded 44 supervised segments. Six pitch and tempo variants plus the original produced 308 training examples. Short and longer examples were mixed over 16 epochs. Transformed copies do not increase the number of speakers. One passage was kept out of the final training set.

## Comparing the Android recognizers

We ran the existing Android 1.3.5 recognizer and the R27 decoding path on the same PCM, on an offline Android 11 x86_64 emulator. In each of four folds, eight utterances and all derived variants were excluded from training that fold's reader. Each of the 32 utterances was scored once out of fold. The same speaker occurs in training and evaluation. We used these recordings during development, so this is a development comparison. The model archive contains the final reader, not four validation readers.

| Metric | Android 1.3.5 | R27 |
| --- | ---: | ---: |
| Exact utterances, 1–3 words | 3/10 | 4/10 |
| Word edits, 1–3 words | 8/24 | 8/24 |
| Character edits, 1–3 words | 10/138 | 12/138 |
| Exact utterances, 4+ words | 1/22 | 8/22 |
| Exact utterances, all | 4/32 | 12/32 |
| Word error rate | 39.38% | 21.88% |
| Character error rate | 7.39% | 4.48% |

The four previous exact matches stayed correct. Most gains came from longer phrases. For short speech the additional exact match came with more character edits on two other utterances. Word errors count insertions, deletions and substitutions of space-delimited words. Character errors ignore spaces. Case and apostrophes matter.

On the separate 31-word passage held out of final training, word edits fell from 15 to 9 and character edits from 23 to 12. The two systems used identical pause boundaries. One passage cannot establish long-form performance.

These figures include the application's language and dictionary rescoring. The standalone greedy Python example may give different results. The entire evaluation uses one contributor and does not measure performance on unrelated voices, dialects, hardware or background noise. The human recordings and reference transcripts remain private.

## 日本語

初期公開版の標準認識器を出発点に、提供された肉声だけで追加学習しました。35本のうち長文1本を除いた34本を44区間に分け、ピッチやテンポを変えた例を含めて308通りにし、短い発話と長い発話を混ぜて16周学習しています。

上の表は、検査対象の元録音とその加工音声を学習から外した4分割の検査です。4語以上では22本中1本から8本が完全一致になりました。1〜3語では10本中3本から4本に増えましたが、単語の誤りは8個のまま、文字の誤りは10個から12個に増えました。最終学習からも外した31語の長文では、単語の誤りが15個から9個に減りました。

話者は共通です。別の人や異なるマイクでも同じ精度になるかは未確認です。数値にはアプリの候補比較が含まれます。単体のPythonサンプルは簡単な復号を使います。提供された録音や正解文は公開していません。
