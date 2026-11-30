# Bỏ con ngựa con khỏi giong-rig.glb: xóa các tam giác có đỉnh gắn vào xương "horse".
import json, struct, sys, numpy as np
src, dst = sys.argv[1], sys.argv[2]
b = open(src, 'rb').read()
jl = struct.unpack('<I', b[12:16])[0]
j = json.loads(b[20:20+jl])
p = 20 + jl
bl = struct.unpack('<I', b[p:p+4])[0]
binb = bytearray(b[p+8:p+8+bl])
CT = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def read(ai):
    a = j['accessors'][ai]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0)
    dt = np.dtype(CT[a['componentType']]); n = NC[a['type']]
    stride = bv.get('byteStride', 0) or dt.itemsize * n
    raw = np.frombuffer(bytes(binb[off:off + stride * (a['count'] - 1) + dt.itemsize * n]), dtype=np.uint8)
    out = np.lib.stride_tricks.as_strided(raw, shape=(a['count'], dt.itemsize * n), strides=(stride, 1)).copy()
    arr = out.view(dt).reshape(a['count'], n)
    if a.get('normalized'):
        arr = arr.astype(np.float32) / np.iinfo(dt).max
    return arr
skin = j['skins'][0]
names = [j['nodes'][k].get('name') for k in skin['joints']]
hj = names.index('horse')
prim = j['meshes'][0]['primitives'][0]
J = read(prim['attributes']['JOINTS_0']); W = read(prim['attributes']['WEIGHTS_0'])
horse_w = ((J == hj) * W).sum(1)
idx = read(prim['indices']).reshape(-1, 3)
keep = ~(horse_w[idx] > 0.3).any(1)
print('tam giac: %d -> %d (bo %d)' % (len(idx), keep.sum(), (~keep).sum()))
new = idx[keep].astype(np.uint32).ravel()
while len(binb) % 4: binb.append(0)
off = len(binb); binb += new.tobytes()
j['bufferViews'].append({'buffer': 0, 'byteOffset': off, 'byteLength': new.nbytes, 'target': 34963})
j['accessors'].append({'bufferView': len(j['bufferViews']) - 1, 'componentType': 5125, 'count': int(new.size), 'type': 'SCALAR'})
prim['indices'] = len(j['accessors']) - 1
while len(binb) % 4: binb.append(0)
j['buffers'][0]['byteLength'] = len(binb)
js = json.dumps(j, separators=(',', ':')).encode()
while len(js) % 4: js += b' '
out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(binb)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(binb), 0x004E4942) + bytes(binb)
open(dst, 'wb').write(out)
