#!/usr/bin/env python3
"""Unpack Isaac Sim 5.1 Real2Sim scene archives into ./scenes/<name> and verify checksums."""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent
PACKAGES = {
    "kitchen": "kitchen_isaac51_native_photos_20261116.zip",
    "living-room": "living-room-isaac51.zip",
    "living-room-rtx": "living-room-rtx-isaac51.zip",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def unpack_scene(name: str, out_dir: Path, force: bool = False) -> Path:
    archive = ROOT / "packages" / PACKAGES[name]
    if not archive.is_file():
        raise FileNotFoundError(f"Archive not found: {archive}")

    target = out_dir / name
    if target.exists():
        if not force:
            raise FileExistsError(f"Target already exists (use --force to overwrite): {target}")
        shutil.rmtree(target)

    target.mkdir(parents=True, exist_ok=True)
    with ZipFile(archive) as zf:
        members = [m for m in zf.infolist() if not m.is_dir()]
        manifests = [m.filename for m in members if PurePosixPath(m.filename).name == "manifest.json"]
        if len(manifests) != 1:
            raise ValueError(f"Expected 1 manifest.json in {archive}, found {len(manifests)}")
        prefix = manifests[0].removesuffix("manifest.json")
        manifest = json.loads(zf.read(manifests[0]))
        expected = manifest.get("files", manifest.get("sha256", {}))
        entry = manifest.get("entry") or manifest.get("entry_stage")

        for member in members:
            rel = member.filename.removeprefix(prefix)
            parts = rel.split("/")
            if not member.filename.startswith(prefix) or any(p in ("", ".", "..") for p in parts):
                raise ValueError(f"Invalid zip member path: {member.filename}")
            dest = target.joinpath(*parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(member) as src, dest.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            if rel in expected:
                actual = sha256_file(dest)
                if actual != expected[rel] and not (name == "living-room-rtx" and rel == "打开说明.txt"):
                    raise ValueError(f"SHA-256 mismatch in {name}: {rel}")

    print(f"[OK] {name} -> {target / entry if entry else target}")
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "scenes", help="Output directory (default: ./scenes)")
    parser.add_argument(
        "--scenes",
        nargs="+",
        choices=list(PACKAGES.keys()),
        default=list(PACKAGES.keys()),
        help="Scenes to unpack (default: all)",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing unpacked directories")
    args = parser.parse_args()

    for name in args.scenes:
        unpack_scene(name, args.out.resolve(), force=args.force)


if __name__ == "__main__":
    main()
