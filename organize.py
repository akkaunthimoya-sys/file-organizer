#!/usr/bin/env python3
"""Organize files by extension. Dry-run by default; add --apply to move."""
import argparse
import shutil
from pathlib import Path


def organize(directory: Path, apply: bool = False) -> None:
    for source in sorted(directory.iterdir()):
        if not source.is_file() or source.is_symlink() or source.name.startswith('.'):
            continue
        extension = source.suffix.lower().lstrip('.') or 'no-extension'
        if extension != 'no-extension' and not extension.isalnum():
            extension = 'other'
        destination = directory / extension
        if destination.is_symlink():
            print(f'SKIP (symlink folder): {destination}')
            continue
        target = destination / source.name
        if target.exists():
            print(f'SKIP (exists): {source.name} -> {target}')
            continue
        print(f'{"MOVE" if apply else "PLAN"}: {source.name} -> {target}')
        if apply:
            target.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(target))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, help='Directory to organize')
    parser.add_argument('--apply', action='store_true', help='Actually move files')
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error('directory must exist')
    organize(args.directory, args.apply)


if __name__ == '__main__':
    main()
