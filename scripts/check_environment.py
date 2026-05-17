"""Check whether the local Python environment is ready for this project."""

from __future__ import annotations

import importlib
import platform
import sys


PACKAGES = [
    "numpy",
    "pandas",
    "matplotlib",
    "sklearn",
    "torch",
    "torchvision",
    "medmnist",
    "cv2",
    "PIL",
]


def main() -> None:
    print("Chest X-ray AI Lab environment check")
    print("=" * 42)
    print(f"Python: {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print()

    missing: list[str] = []
    for package in PACKAGES:
        try:
            module = importlib.import_module(package)
            version = getattr(module, "__version__", "installed")
            print(f"[OK] {package}: {version}")
        except ImportError:
            missing.append(package)
            print(f"[MISSING] {package}")

    print()
    if missing:
        print("Some packages are missing. Try:")
        print("  pip install -r requirements.txt")
    else:
        print("All checked packages are available. You are ready for the first dataset step.")


if __name__ == "__main__":
    main()

