# voice-ime-models

Converted speech-recognition weights for the offline voice keyboard [jyummy/voice-ime](https://github.com/jyummy/voice-ime) (private).
This repository contains **weights only, no code**. The files are attached to the GitHub Releases of this repo.

| File | Source model | Format | Size |
|---|---|---|---|
| `qwen3-asr-0.6b-int8.qasr` | [Qwen/Qwen3-ASR-0.6B](https://huggingface.co/Qwen/Qwen3-ASR-0.6B) | QASR v1, int8 weights | ~788 MB |

`.sha256` files next to each asset hold the SHA-256 the app verifies after download.

## What was changed

The original BF16 safetensors were converted with an offline script:

- Linear/conv weights quantized to symmetric int8: one scale per output row (text decoder, audio-encoder linears),
  one scale per (row, 32-input block) for the two audio-encoder 3x3 convolutions.
- Norm weights, biases and the first conv kept in fp32. Tied embedding/LM head stored once.
- q/k/v and gate/up projections concatenated; weights re-laid out in 2-row x 8-column blocks for ARM int8 kernels.
- Tokenizer vocabulary (byte-level BPE, decode only) and the chat-template prompt token ids embedded in the header.

The quantized weights are a derivative of the original model and are **not** numerically identical to it.

## License and attribution

Qwen3-ASR-0.6B is released by the Qwen team (Alibaba Cloud) under the Apache License 2.0
(see the [model card](https://huggingface.co/Qwen/Qwen3-ASR-0.6B)). The converted files here are distributed under the same
license; a copy is in [LICENSE](LICENSE). All credit for the model goes to the original authors.
Modifications: format conversion and int8 quantization as described above.
