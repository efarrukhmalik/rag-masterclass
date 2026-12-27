"""Run each checkpoint's tests in a separate Python process."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import shutil


ROOT = Path(__file__).resolve().parents[1]


def main():
    checkpoints = [
        *(f"hour{hour:02}" for hour in range(1, 22)),
        "start-here-hour08", "start-here-hour15", "final",
    ]
    with TemporaryDirectory(prefix="rag-masterclass-") as temp:
        sandbox = Path(temp)
        for name in checkpoints:
            source = ROOT / name
            if not (source / "tests").is_dir():
                continue
            destination = sandbox / name
            shutil.copytree(source, destination)
            print(f"\n{name}", flush=True)
            result = subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                cwd=destination, check=False,
            )
            if result.returncode:
                return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
