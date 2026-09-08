# Third-party notices

ClawChips is distributed under the MIT License. The `RKClawServer/` source
tree is also MIT-licensed. Bundled or referenced components retain their
upstream licenses:

| Component | Source | Revision | License | Distribution in this repository |
| --- | --- | --- | --- | --- |
| XGrammar | <https://github.com/mlc-ai/xgrammar> | `557becfb64c503ae9c04344b0047661f43f44320` | Apache-2.0 | Git submodule at `RKClawServer/native/3rdparty/xgrammar` |
| PicoJSON | <https://github.com/kazuho/picojson> | Included by the pinned XGrammar revision | BSD-2-Clause | Object code incorporated into `librkclaw_native.so` |
| RKNN3 tokenizer | <https://github.com/airockchip/rknn3-model-zoo/tree/174e44c77230735b1458946debb62b3982c1ee58/tokenizer> | `174e44c77230735b1458946debb62b3982c1ee58` | Apache-2.0 | Header and prebuilt static libraries under `RKClawServer/native/3rdparty/tokenizer` |
| llama.cpp vocabulary implementation and ggml | <https://github.com/airockchip/rknn3-model-zoo/tree/174e44c77230735b1458946debb62b3982c1ee58/tokenizer/thirdparty/llama_vocab> | `174e44c77230735b1458946debb62b3982c1ee58` | MIT | Object code incorporated into the prebuilt tokenizer static libraries |
| Nanobot | <https://github.com/HKUDS/nanobot> | RK branch commit recorded in `release-manifest.yaml` | MIT | Referenced by the product package; source is not copied here |

The imported RKClawServer tree includes the applicable license texts, copyright notices, and Tokenizer build provenance under `RKClawServer/licenses` and `RKClawServer/native/3rdparty`. XGrammar also includes its own nested third-party license files. Models, RKNN3 Toolkit Lite, Nanobot packages, and board-side Skills are not redistributed by this Git repository and remain subject to their own release terms.
