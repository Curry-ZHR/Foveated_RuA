#!/usr/bin/env python3
"""Download and verify a GazePredictor checkpoint and its TFDS dataset."""

import argparse
from contextlib import contextmanager
from http.client import IncompleteRead
import json
from pathlib import Path, PurePosixPath
import shutil
import sys
import tarfile
import tempfile
import time
from urllib.error import URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "scripts"))
from download_weights import digest


def matches(path, spec):
    return (
        path.is_file() and path.stat().st_size == spec["bytes"]
        and digest(path) == spec["sha256"]
    )


@contextmanager
def temporary_destination(target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, prefix=f".{target.name}.", delete=False) as stream:
        path = Path(stream.name)
    try:
        yield path
    finally:
        path.unlink(missing_ok=True)


def acquire_asset(metadata, spec, directory, offline):
    asset = directory / spec["name"]
    if matches(asset, spec):
        return asset
    if offline:
        raise ValueError(f"Missing asset or checksum mismatch: {asset}")

    url = metadata["download_base"] + quote(spec["name"])
    request = Request(url, headers={"User-Agent": "RevertVLA-GazePredictor"})
    print(f"Downloading {spec['name']} ({spec['bytes']:,} bytes)", flush=True)
    for attempt in range(3):
        try:
            with temporary_destination(asset) as temporary:
                with urlopen(request, timeout=90) as source, temporary.open("wb") as out:
                    shutil.copyfileobj(source, out, length=4 * 1024 * 1024)
                if not matches(temporary, spec):
                    raise ValueError(f"Downloaded checksum mismatch: {spec['name']}")
                temporary.replace(asset)
            return asset
        except (URLError, TimeoutError, IncompleteRead, ValueError):
            if attempt == 2:
                raise
            time.sleep(2 ** (attempt + 1))


def restore_file(source, root, destination, spec):
    target = root / destination
    if not target.resolve().is_relative_to(root):
        raise ValueError(f"Unexpected asset destination: {target}")
    if matches(target, spec):
        return
    if target.exists():
        raise FileExistsError(f"Different file exists: {target}")
    with temporary_destination(target) as temporary:
        with temporary.open("wb") as out:
            shutil.copyfileobj(source, out, length=4 * 1024 * 1024)
        if not matches(temporary, spec):
            raise ValueError(f"Restored checksum mismatch: {target}")
        temporary.replace(target)


def restore_archive(asset, root, files):
    with tarfile.open(asset, "r:gz") as bundle:
        for member in bundle:
            name = PurePosixPath(member.name)
            if name.is_absolute() or ".." in name.parts or str(name) not in files or not member.isfile():
                raise ValueError(f"Unexpected archive entry: {member.name}")
            with bundle.extractfile(member) as source:
                restore_file(source, root, str(name), files[str(name)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", choices=("42sku", "71sku"), default="42sku")
    parser.add_argument("--cache-dir", type=Path)
    parser.add_argument("--asset-dir", type=Path, help="Use a directory of downloaded Release assets")
    args = parser.parse_args()

    root = ROOT / "71sku" if args.bundle == "71sku" else ROOT
    metadata = json.loads((root / "assets.json").read_text())
    files = json.loads((root / "files.json").read_text())
    directory = args.asset_dir or args.cache_dir or ROOT.parent / ".cache/gazepredictor" / args.bundle
    for spec in metadata["assets"]:
        asset = acquire_asset(metadata, spec, directory, offline=args.asset_dir is not None)
        if spec["kind"] == "tar.gz":
            restore_archive(asset, root, files)
        elif spec["kind"] == "file":
            with asset.open("rb") as source:
                restore_file(source, root, spec["destination"], files[spec["destination"]])
        else:
            raise ValueError(f"Invalid asset entry: {spec['name']}")
        print(f"Verified and restored {spec['name']}", flush=True)

    for name, spec in files.items():
        if not matches(root / name, spec):
            raise ValueError(f"Restored file missing or invalid: {name}")
    print(f"Verified all {len(files):,} restored checkpoint and dataset files.")


if __name__ == "__main__":
    main()
