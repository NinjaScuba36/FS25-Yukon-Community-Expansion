"""Validate initial project manifest; this is NOT FS25 gameplay validation."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'manifests/dependencies.json').read_text(encoding='utf-8'))
assert manifest['schema_version'] == 1
assert manifest['status'] in {'AUDIT_PENDING', 'AUDIT_IN_PROGRESS', 'AUDITED'}
required = set(manifest['dependency_record_required_fields'])
classes = set(manifest['allowed_classifications'])
for i, dep in enumerate(manifest['dependencies']):
    assert required <= dep.keys(), f'Missing fields in dependency {i}'
    assert dep['classification'] in classes, f'Invalid classification in dependency {i}'
if manifest['public_release_approved']:
    assert manifest['status'] == 'AUDITED'
    assert isinstance(manifest['verified_required_zip_count'], int)
print('Manifest structure valid; this does not verify mod compatibility or rights.')
