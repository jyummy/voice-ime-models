# zhiyi-ml-flash (ML-Flash-next-preview-1114), mirrored for voice-ime

Source: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash (files from `onnx/slim/`), by the Zhiyi IME project
(https://github.com/dd1000001000/zhiyi_ime, models: https://github.com/dd1000001000/zhiyi_models).
License: Apache License 2.0 (see LICENSE, copied unchanged from onnx/slim/LICENSE).
Base model: jhu-clsp/mmBERT-small; tokenizer: mmBERT (Gemma vocabulary).

Unchanged files: laya.one.next.slim.onnx, tokenizer.json, unified_vocab.json, next_rows.json, rl_agent_config.json, LICENSE.

Derived files (made by voice-ime tools/zhiyi/convert_tables.py from the files above, same license):
zhiyi_tok.bin (tokenizer.json: single-character tokens, byte-fallback ids, BPE merges),
zhiyi_rows.bin (next_rows.json: row texts, end row, zh/en row masks), zhiyi_units.txt (unified_vocab.json units).
