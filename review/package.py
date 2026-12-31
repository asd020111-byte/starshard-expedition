"""Produce a static, review-only ZIP. Run at repo root with a new output filename."""
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_STORED

loader = Path('index.html').read_text()
part = re.search(r'parts=\["(part-1.8.7-pt-art03b-00.txt)"\]',loader)[1]
with ZipFile(sys.argv[1], 'x', compression=ZIP_STORED) as bundle:
    for path in [Path("index.html"), Path(part), *Path('art-review-sfx').glob('*.ogg'),
                 *Path('assets').rglob('*'), *Path('sfx665').rglob('*'), *Path('cards').rglob('*')]:
        if path.is_file() and not path.match('assets/index-*.js'):
            assert not path.is_symlink()
            bundle.write(path)
    bundle.writestr('_headers',"""/*
  Content-Security-Policy: connect-src 'self' blob: data:; form-action 'none'; frame-ancestors 'none'; frame-src 'none'; base-uri 'self'
  Referrer-Policy: no-referrer
""")
