"""Godot 4.7 không đọc được ảnh JPEG mà Blender ghi vào GLB. Script này lấy ảnh trong GLB,
ghi lại bằng sips (macOS) thành JPEG chuẩn và đóng gói lại GLB. Dùng: python3 glb_sua_anh.py a.glb [b.glb ...]"""
import json, struct, subprocess, sys, tempfile, os

def sua(path):
    d = open(path, 'rb').read()
    l = struct.unpack('<I', d[12:16])[0]
    j = json.loads(d[20:20 + l])
    b0 = 20 + l + 8
    blen = struct.unpack('<I', d[20 + l:24 + l])[0]
    binb = d[b0:b0 + blen]
    views = [binb[v.get('byteOffset', 0):v.get('byteOffset', 0) + v['byteLength']] for v in j['bufferViews']]
    for im in j.get('images', []):
        i = im['bufferView']
        with tempfile.TemporaryDirectory() as t:
            a, b = os.path.join(t, 'a.jpg'), os.path.join(t, 'b.jpg')
            open(a, 'wb').write(views[i])
            subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '90', a, '--out', b], check=True, capture_output=True)
            views[i] = open(b, 'rb').read()
        im['mimeType'] = 'image/jpeg'
    out = b''
    for v, data in zip(j['bufferViews'], views):
        out += b'\0' * ((-len(out)) % 4)
        v['byteOffset'] = len(out)
        v['byteLength'] = len(data)
        out += data
    out += b'\0' * ((-len(out)) % 4)
    j['buffers'][0]['byteLength'] = len(out)
    js = json.dumps(j, separators=(',', ':')).encode()
    js += b' ' * ((-len(js)) % 4)
    total = 12 + 8 + len(js) + 8 + len(out)
    with open(path, 'wb') as f:
        f.write(struct.pack('<4sII', b'glTF', 2, total))
        f.write(struct.pack('<I4s', len(js), b'JSON') + js)
        f.write(struct.pack('<I4s', len(out), b'BIN\0') + out)
    print('sua', path, total)

for p in sys.argv[1:]:
    sua(p)
