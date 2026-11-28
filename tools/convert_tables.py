#!/usr/bin/env python3
"""zhiyi-ml-flash (Apache-2.0) side tables -> compact binaries the app reads (no 34 MB JSON parse on the phone).

  convert_tables.py <dir with tokenizer.json, next_rows.json, unified_vocab.json> <out dir>

zhiyi_tok.bin  "ZTK1" u32 unk, u32 nChars, {u32 codepoint, u32 id}*nChars (single-character tokens),
               u32 byteIds[256] (<0x00>..<0xFF>), u32 nMerges, u64 keys[n] (left<<32|right, sorted),
               u32 ranks[n], u32 results[n]            -- Gemma BPE: normalizer ' '->'▁', Metaspace (prepend, split)
zhiyi_rows.bin "ZRW1" u32 nRows, u32 end, u32 maxWordTokens, u32 poolBytes, u32 offsets[nRows+1], pool (UTF-8),
               then 3 lists {u32 n, u32 rows[n]}: allow_zh, first_en, cont_en
zhiyi_units.txt one unit per line (index = unit id; "f:san" = full syllable)
"""
import json, struct, sys, os

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
t = json.load(open(os.path.join(src, 'tokenizer.json'), encoding='utf-8'))
vocab = t['model']['vocab']
chars = sorted((ord(k), v) for k, v in vocab.items() if len(k) == 1)
byte_ids = [vocab.get('<0x%02X>' % b, vocab['<unk>']) for b in range(256)]
merges = []
for rank, m in enumerate(t['model']['merges']):
    a, b = (m if isinstance(m, list) else m.split(' ', 1))
    if a in vocab and b in vocab and a + b in vocab:
        merges.append(((vocab[a] << 32) | vocab[b], rank, vocab[a + b]))
merges.sort()
with open(os.path.join(out, 'zhiyi_tok.bin'), 'wb') as f:
    f.write(b'ZTK1' + struct.pack('<II', vocab['<unk>'], len(chars)))
    for cp, i in chars:
        f.write(struct.pack('<II', cp, i))
    f.write(struct.pack('<256I', *byte_ids))
    f.write(struct.pack('<I', len(merges)))
    f.write(struct.pack('<%dQ' % len(merges), *[m[0] for m in merges]))
    f.write(struct.pack('<%dI' % len(merges), *[m[1] for m in merges]))
    f.write(struct.pack('<%dI' % len(merges), *[m[2] for m in merges]))
R = json.load(open(os.path.join(src, 'next_rows.json'), encoding='utf-8'))
pool = bytearray(); offs = [0]
for s in R['text']:
    pool += s.encode('utf-8'); offs.append(len(pool))
with open(os.path.join(out, 'zhiyi_rows.bin'), 'wb') as f:
    f.write(b'ZRW1' + struct.pack('<IIII', R['rows'], R['end'], R['max_word_tokens'], len(pool)))
    f.write(struct.pack('<%dI' % len(offs), *offs)); f.write(pool)
    for k in ('allow_zh', 'first_en', 'cont_en'):
        f.write(struct.pack('<I', len(R[k])) + struct.pack('<%dI' % len(R[k]), *R[k]))
V = json.load(open(os.path.join(src, 'unified_vocab.json'), encoding='utf-8'))
open(os.path.join(out, 'zhiyi_units.txt'), 'w', encoding='utf-8').write('\n'.join(V['units']) + '\n')
print('chars', len(chars), 'merges', len(merges), 'rows', R['rows'])
