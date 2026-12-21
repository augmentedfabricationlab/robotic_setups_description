"""Fetch only the vendor files used by the URDF. No vendor build scripts run."""
from hashlib import sha256
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def verified(path, digest):
    if not path.is_file():
        return False
    with path.open("rb") as f:
        h = sha256()
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest() == digest


def prepare(cache, output):
    for line in Path(__file__).with_name("meshes.lock").read_text().splitlines():
        digest, name, url = line.split()
        if Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(name)
        src = cache / name
        if not verified(src, digest):
            print("Fetching", name, flush=True)
            src.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=src.parent) as tmp:
                part = Path(tmp) / "download"
                subprocess.run([
                    "curl", "--fail", "--silent", "--show-error", "--location",
                    "--proto", "=https", "--retry", "3", "--connect-timeout", "12",
                    "--max-time", "180", "--max-filesize", "75000000",
                    "-H", "Accept: application/vnd.github.raw+json",
                    "--output", str(part), url
                ], check=True)
                if not verified(part, digest):
                    raise ValueError(f"Unexpected download for {name}. Check the upstream revision.")
                part.replace(src)
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if not verified(target, digest):
            shutil.copyfile(src, target)


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), Path(sys.argv[2]))
