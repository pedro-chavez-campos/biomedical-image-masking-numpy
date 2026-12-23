"""Zero-loop NumPy utilities for RGBA image ROI slicing and boolean masking."""

from __future__ import annotations

import numpy as np
from PIL import Image


def load_rgba_array(image_path: str) -> np.ndarray:
    """Load an image file as an RGBA uint8 NumPy array."""
    return np.asarray(Image.open(image_path).convert("RGBA"), dtype=np.uint8)


def extract_roi_view(image: np.ndarray, top: int, left: int, size: int) -> np.ndarray:
    """Return a zero-copy NumPy view of a square ROI."""
    return image[top : top + size, left : left + size, :]


def segment_dark_region(image: np.ndarray, threshold: int = 120, channel: int = 2) -> dict[str, object]:
    """Segment dark regions using a single-channel boolean mask (no pixel loops).

    Args:
        image: RGBA or RGB image array of shape (H, W, C).
        threshold: Upper intensity cutoff on the selected channel.
        channel: Color channel index (0=R, 1=G, 2=B).

    Returns:
        Dictionary with mask, pixel count, area fraction, and RGB mean/std.
    """
    mask = image[:, :, channel] < threshold
    rgb = image[:, :, :3]
    selected = rgb[mask]

    return {
        "mask": mask,
        "pixel_count": int(np.sum(mask)),
        "total_pixels": int(mask.size),
        "area_fraction": float(np.mean(mask)),
        "rgb_mean": selected.mean(axis=0).round(2) if selected.size else None,
        "rgb_std": selected.std(axis=0).round(2) if selected.size else None,
    }


def apply_alpha_mask(image: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Return a copy of the RGBA image with non-masked pixels made transparent."""
    out = image.copy()
    out[:, :, 3] = np.where(mask, 255, 0).astype(np.uint8)
    return out


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Segment dark regions in an image using NumPy boolean masking.")
    parser.add_argument("image_path", help="Path to the input PNG/JPG image.")
    parser.add_argument("--threshold", type=int, default=120, help="Intensity cutoff (default: 120).")
    parser.add_argument("--channel", type=int, default=2, choices=[0, 1, 2], help="Channel index 0=R, 1=G, 2=B.")
    parser.add_argument("--save-alpha", help="Optional output PNG path with background set transparent.")
    args = parser.parse_args()

    arr = load_rgba_array(args.image_path)
    stats = segment_dark_region(arr, threshold=args.threshold, channel=args.channel)
    print(f"Image shape: {arr.shape}")
    print(f"Masked pixels: {stats['pixel_count']} / {stats['total_pixels']} ({stats['area_fraction']*100:.2f}%)")
    print(f"RGB mean: {stats['rgb_mean']} | RGB std: {stats['rgb_std']}")
    if args.save_alpha:
        masked_img = apply_alpha_mask(arr, stats["mask"])
        Image.fromarray(masked_img, mode="RGBA").save(args.save_alpha)
        print(f"Saved alpha-masked output -> {args.save_alpha}")
