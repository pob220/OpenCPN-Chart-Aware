"""Verify every shipped file in the per-user Windows installation."""
import hashlib
import os
from pathlib import Path

app = Path(os.environ['LOCALAPPDATA']) / 'Programs' / 'OpenCPN Chart-Aware Preview'
manifest = Path(__file__).with_name('files.sha256').read_text(encoding='utf-8')
for line in manifest.splitlines():
    expected, name = line.split('  ', 1)
    if hashlib.sha256((app / name).read_bytes()).hexdigest() != expected:
        raise SystemExit(f'Payload mismatch for {name}')
print(f'Checked {len(manifest.splitlines())} installed files')
