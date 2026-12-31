"""Verify the offline review loader and run patch tests from repository root."""
import base64, gzip, hashlib, pathlib, re, subprocess, tempfile
from pathlib import Path

loader = Path('index.html').read_text()
name, size, digest = re.search(r'parts=\["([^"]+)"\],sizes=\[(\d+)\],SHA="(\w+)"', loader).groups()
packed = Path(name).read_bytes()
assert len(packed) == int(size)
game = gzip.decompress(base64.b85decode(packed))
assert hashlib.sha256(game).hexdigest() == digest
assert b'workers.dev' not in game
for doc in [loader, game.decode()]:
    assert "connect-src 'self' data: blob:" in doc
    for script in re.findall(r'<script[^>]*>(.*?)</script>', doc, re.S):
        subprocess.run(['node','--input-type=module','--check'], input=script.encode(), check=True)
with tempfile.TemporaryDirectory() as folder:
    page = Path(folder) / 'game.html'
    page.write_bytes(game)
    subprocess.run(['node','review/test-art02.mjs',page],check=True)
