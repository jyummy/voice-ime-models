#!/usr/bin/env python3
"""laya.one.next.slim.onnx keeps every input as an overridable initializer (graph input + default value). ONNX Runtime's
Java API only accepts graph inputs that are not initializers, so this writes a copy where those defaults are removed:
the same graph, every input required.  make_inputs_graph.py <in.onnx> <out.onnx>"""
import sys, onnx
m = onnx.load(sys.argv[1])
names = {i.name for i in m.graph.input}
keep = [t for t in m.graph.initializer if t.name not in names]
dropped = [t.name for t in m.graph.initializer if t.name in names]
del m.graph.initializer[:]
m.graph.initializer.extend(keep)
onnx.save(m, sys.argv[2])
print("inputs now required:", dropped)
