"""Read-only inventory of a supplied project tree.

Classification is deliberately based on filenames, not content validation. No
file is represented as imported or analyzed by ARC merely because it is listed.
"""
import hashlib
import os
import stat
from collections import Counter
from pathlib import Path


def classify(name):
    lower = name.lower()
    if lower == 'global-metadata.dat':
        return 'il2cpp_metadata'
    if lower in ('libil2cpp.so', 'gameassembly.dll', 'unityframework'):
        return 'il2cpp_binary'
    if lower.endswith('.cs'):
        return 'csharp_source'
    if lower.endswith('.meta'):
        return 'unity_meta'
    if lower.endswith(('.unity', '.prefab', '.asset', '.mat', '.controller', '.anim')):
        return 'unity_project_asset'
    if lower.endswith(('.assets', '.bundle', '.unity3d', '.ress', '.resource')):
        return 'unity_runtime_asset'
    if lower.endswith(('.dll', '.so', '.dylib', '.exe')):
        return 'binary'
    return 'other'


def _hash(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def inventory(root, hash_files=False):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise ValueError('inventory root must be a directory')
    entries, errors = [], []

    def onerror(exc):
        errors.append({'path': os.path.relpath(exc.filename, root) if exc.filename else '.',
                       'error': str(exc)})

    for directory, dirs, files in os.walk(root, topdown=True, onerror=onerror, followlinks=False):
        directory = Path(directory)
        dirs.sort()
        files.sort()
        for name in list(dirs):
            path = directory / name
            if path.is_symlink():
                entries.append({'path': path.relative_to(root).as_posix(), 'kind': 'symlink',
                                'status': 'skipped', 'reason': 'directory symlink'})
                dirs.remove(name)
        for name in files:
            path = directory / name
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                entries.append({'path': rel, 'kind': 'symlink', 'status': 'skipped',
                                'reason': 'file symlink'})
                continue
            item = {'path': rel, 'kind': classify(name), 'status': 'inventoried'}
            try:
                info = path.stat()
                if not stat.S_ISREG(info.st_mode):
                    item.update(status='skipped', reason='not a regular file')
                    entries.append(item)
                    continue
                item['size_bytes'] = info.st_size
                if hash_files:
                    item['sha256'] = _hash(path)
            except OSError as exc:
                item['status'] = 'error'
                item['error'] = str(exc)
            entries.append(item)
    counts = Counter(item['kind'] for item in entries)
    return {'schema': 'chimera.inventory.v1', 'root': str(root),
            'classification': 'filename_only', 'arc_import': 'not_started',
            'hash_files': hash_files, 'counts_by_kind': dict(sorted(counts.items())),
            'counts_by_status': dict(sorted(Counter(item['status'] for item in entries).items())),
            'directory_errors': errors, 'entries': entries}
