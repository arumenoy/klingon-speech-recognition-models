# Component licenses

This distribution contains separately licensed components. There is no blanket MIT or Apache license for the entire bundle, and no application-source license is granted by this release.

| Files | Applicable terms |
| --- | --- |
| `models/language.onnx` | Takahiro Yonemura's contributions: [CC BY 4.0](licenses/CC-BY-4.0.txt) |
| `models/reader.onnx` | R27 additions by the publisher are available for free download and use in personal experiments and noncommercial speech recognition research. See the scope below. |
| Release documentation, `tokens.json`, `inference-config.json`, manifests and publisher-authored configuration | Takahiro Yonemura's contributions: CC BY 4.0 |
| `models/zipa.onnx` | ZIPA / AnySpeech: CC BY 4.0; original weights retained |
| `models/sensevoice-prefix.onnx` | [FunASR Model Open Source License Agreement 1.1](licenses/SenseVoiceSmall-MODEL_LICENSE.txt); modified graph, retained upstream weights and model identity |
| boQwI' dictionary entries and affix data in `models/lexicon.tsv` | [Apache License 2.0](licenses/Apache-2.0.txt); see [dictionary notice](licenses/DICTIONARY-NOTICE.txt) |
| Corpus-derived word and adjacent-word statistics in `models/lexicon.tsv` | Publisher's contributions under CC BY 4.0, with the source attributions in [ATTRIBUTION.md](ATTRIBUTION.md) retained |

The original reader and all previously released material retain their existing terms. The new R27 adaptation is provided for the use above. This update makes no additional grant for commercial exploitation or redistribution of the R27 additions. For other uses, contact the publisher. The two Python examples are provided under CC BY 4.0 for the publisher’s contributions.

Copyright (c) 2026 Takahiro Yonemura, for the publisher's contributions.

CC BY 4.0 permits copying, sharing and adapting the covered material, including for commercial purposes, subject to its terms. Credit the publisher, retain third-party credit and license notices, link the applicable licenses, and identify your changes. The SenseVoice component has its own agreement; do not relabel it as CC BY or Apache.

Suggested publisher credit: **Klingon Speech Recognition Models, Takahiro Yonemura (arumenoy), v2.0.0, https://github.com/arumenoy/klingon-speech-recognition-models**. Upstream component credits must accompany this credit when those components are redistributed.

The license grants only rights the licensor holds. It does not license third-party source recordings, transcript collections, personal voice rights or franchise trademarks. Source recordings and transcript corpora are not distributed here. Training provenance, including sources without a declared open-data license, is disclosed in [ATTRIBUTION.md](ATTRIBUTION.md); their availability on the web is not represented as permission to redistribute them.

The models and documentation are provided without warranty, subject to the applicable license texts. No upstream author or organization is represented as endorsing this release.

## 日本語

ファイルごとに利用条件が異なります。R27 の reader.onnx で今回追加した部分は、個人での試用や非営利の音声認識研究を目的に無料でダウンロードして利用できます。追加部分について、今回の公開で商用利用や再配布を新たに許諾していません。その他の利用については公開者にご相談ください。従来の公開物の条件は変わりません。ZIPA、SenseVoiceSmall、辞書の元の利用条件は維持してください。アプリ本体や第三者の原音声・文章コーパス・商標への権利を許諾するものではありません。再配布時は作者・出典・ライセンスの表示を残し、変更した場合はその旨を明示してください。
