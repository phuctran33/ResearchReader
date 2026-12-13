"""Record and verify the three native installer sets for a single release."""
import argparse
import hashlib
import json
from pathlib import Path

MANIFEST = "candidate.json"
ASSETS = {
    "Windows": ["ResearchReader-Setup-{v}.exe"],
    "macOS": ["ResearchReader-{v}-arm64.dmg", "ResearchReader-{v}-arm64-mac.zip"],
    "Linux": ["ResearchReader-{v}.AppImage"],
}


def digest(path, algorithm):
    hashed = hashlib.new(algorithm)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            hashed.update(chunk)
    return hashed


def record(folder, platform, sha, version):
    names = [name.format(v=version) for name in ASSETS[platform]]
    names += [name + ".blockmap" for name in names if (folder / (name + ".blockmap")).is_file()]
    return {"sha": sha, "version": version, "platform": platform,
            "sha256": {name: digest(folder / name, "sha256").hexdigest() for name in names}}


def verify(folder, platform, sha, version):
    expected = record(folder, platform, sha, version)
    if json.loads((folder / MANIFEST).read_text(encoding="utf-8")) != expected:
        raise ValueError(f"{platform}: candidate manifest mismatch")
    assets = set(expected["sha256"])
    if {p.name for p in folder.iterdir()} != assets | {MANIFEST}:
        raise ValueError(f"{platform}: unexpected release artifact")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("record", "verify"))
    parser.add_argument("folder", type=Path)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--platform", choices=ASSETS)
    args = parser.parse_args()
    if args.mode == "record":
        if not args.platform:
            parser.error("record requires --platform")
        data = record(args.folder, args.platform, args.sha, args.version)
        (args.folder / MANIFEST).write_text(json.dumps(data, indent=2), encoding="utf-8")
    else:
        for platform in ASSETS:
            verify(args.folder / ("researchreader-" + platform), platform, args.sha, args.version)


if __name__ == "__main__":
    main()
