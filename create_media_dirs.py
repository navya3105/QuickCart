import os
from pathlib import Path


def create_placeholder_images():
    """Create placeholder media directories without loading Django settings"""
    base_dir = Path(__file__).resolve().parent
    media_dirs = [
        base_dir / 'media' / 'products',
        base_dir / 'media' / 'profiles',
        base_dir / 'media' / 'carousel',
    ]

    for directory in media_dirs:
        directory.mkdir(parents=True, exist_ok=True)
        print(f"Ensured directory exists: {directory}")


if __name__ == "__main__":
    create_placeholder_images()