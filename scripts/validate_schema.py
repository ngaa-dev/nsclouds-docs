"""Validate generated configs against the downloaded official GitBook schema."""
from pathlib import Path
import sys
import jsonschema
import yaml

root = Path(__file__).resolve().parents[1]
schema = yaml.safe_load(Path(sys.argv[1]).read_text())
for folder in ('chinesedoc', 'englishdoc'):
    jsonschema.Draft202012Validator(schema).validate(
        yaml.safe_load((root / folder / 'gitbook-docs.yaml').read_text()))
    print(f'{folder}: official GitBook schema passed')
