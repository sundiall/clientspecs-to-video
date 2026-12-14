#!/usr/bin/env python3
"""
Automated Reference Sheet Stitcher
Stitches discrete image plates into high-resolution 2x2, 1x4, or 4x1 reference sheets.
"""

import argparse
import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


def parse_args():
    parser = argparse.ArgumentParser(description="Stitch reference image plates into a master grid.")
    parser.add_argument(
        "--inputs", "-i", nargs="+",
        help="List of image paths (2 to 4+ images) or directory containing images."
    )
    parser.add_argument(
        "--output", "-o", default="Assets/ReferenceSheets/Master_Reference_Sheet_4K.png",
        help="Output file path (default: Assets/ReferenceSheets/Master_Reference_Sheet_4K.png)"
    )
    parser.add_argument(
        "--layout", "-l", choices=["2x2", "1x4", "4x1", "auto"], default="2x2",
        help="Grid layout: 2x2 (default), 1x4 (horizontal row), 4x1 (vertical column), auto."
    )
    parser.add_argument(
        "--canvas-width", type=int, default=3840,
        help="Target canvas width in pixels (default: 3840 for 4K UHD)."
    )
    parser.add_argument(
        "--canvas-height", type=int, default=2160,
        help="Target canvas height in pixels (default: 2160 for 4K UHD)."
    )
    parser.add_argument(
        "--gap", type=int, default=24,
        help="Gap spacing between panels in pixels (default: 24)."
    )
    parser.add_argument(
        "--padding", type=int, default=32,
        help="Outer border padding in pixels (default: 32)."
    )
    parser.add_argument(
        "--bg-color", default="#0e121c",
        help="Canvas background color hex or name (default: #0e121c dark glass)."
    )
    parser.add_argument(
        "--labels", nargs="+", default=None,
        help="Optional text labels for each panel (e.g. '01 FRONT' '02 BACK' '03 3/4' '04 SPREAD')."
    )
    parser.add_argument(
        "--test", action="store_true",
        help="Run built-in self-check test and verify stitching functionality."
    )
    return parser.parse_args()


def resolve_input_images(inputs):
    if not inputs:
        # Default scan directory
        default_dir = Path("Assets/ReferenceSheets/Input")
        if default_dir.is_dir():
            files = sorted([
                f for f in default_dir.iterdir()
                if f.suffix.lower() in [".png", ".jpg", ".jpeg", ".webp"]
            ])
            if files:
                return [str(f) for f in files]
        return []

    resolved = []
    for item in inputs:
        p = Path(item)
        if p.is_dir():
            files = sorted([
                f for f in p.iterdir()
                if f.suffix.lower() in [".png", ".jpg", ".jpeg", ".webp"]
            ])
            resolved.extend([str(f) for f in files])
        elif p.is_file():
            resolved.append(str(p))
    return resolved


def calculate_grid_dimensions(count, layout):
    if layout == "2x2":
        return 2, 2
    if layout == "1x4":
        return count, 1
    if layout == "4x1":
        return 1, count
    # auto
    if count <= 2:
        return count, 1
    if count <= 4:
        return 2, 2
    if count <= 6:
        return 3, 2
    return 3, 3


def stitch_images(image_paths, output_path, layout="2x2", canvas_w=3840, canvas_h=2160,
                   gap=24, padding=32, bg_color="#0e121c", labels=None):
    if not image_paths:
        raise ValueError("No input images provided.")

    cols, rows = calculate_grid_dimensions(len(image_paths), layout)
    total_slots = cols * rows

    # Load images
    loaded_images = []
    for path in image_paths[:total_slots]:
        img = Image.open(path).convert("RGBA")
        loaded_images.append(img)

    # Compute cell dimensions
    avail_w = canvas_w - (2 * padding) - ((cols - 1) * gap)
    avail_h = canvas_h - (2 * padding) - ((rows - 1) * gap)
    cell_w = max(10, avail_w // cols)
    cell_h = max(10, avail_h // rows)

    # Create canvas
    canvas = Image.new("RGBA", (canvas_w, canvas_h), bg_color)
    draw = ImageDraw.Draw(canvas)

    # Simple font setup
    try:
        font = ImageFont.truetype("arial.ttf", size=max(16, cell_h // 28))
    except Exception:
        font = ImageFont.load_default()

    for idx, img in enumerate(loaded_images):
        c = idx % cols
        r = idx // cols

        x = padding + c * (cell_w + gap)
        y = padding + r * (cell_h + gap)

        # Fit image maintaining aspect ratio within cell
        img_ratio = img.width / img.height
        cell_ratio = cell_w / cell_h

        if img_ratio > cell_ratio:
            new_w = cell_w
            new_h = int(cell_w / img_ratio)
        else:
            new_h = cell_h
            new_w = int(cell_h * img_ratio)

        resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

        # Center inside cell
        paste_x = x + (cell_w - new_w) // 2
        paste_y = y + (cell_h - new_h) // 2

        # Draw panel container background/border
        draw.rectangle([x, y, x + cell_w, y + cell_h], fill=(20, 24, 36, 180), outline=(255, 255, 255, 25), width=2)
        canvas.paste(resized, (paste_x, paste_y), resized)

        # Add label if provided
        label_text = None
        if labels and idx < len(labels):
            label_text = labels[idx]
        elif not labels:
            label_text = f"PANEL {idx + 1:02d}"

        if label_text:
            # Draw label pill
            bbox = font.getbbox(label_text) if hasattr(font, "getbbox") else (0, 0, len(label_text) * 8, 16)
            text_w = bbox[2] - bbox[0]
            text_h = bbox[3] - bbox[1]
            pill_pad = 8
            pill_x1 = x + 16
            pill_y1 = y + 16
            pill_x2 = pill_x1 + text_w + (pill_pad * 2)
            pill_y2 = pill_y1 + text_h + (pill_pad * 2)

            draw.rounded_rectangle([pill_x1, pill_y1, pill_x2, pill_y2], radius=6, fill=(10, 14, 22, 220), outline=(56, 189, 248, 120), width=1)
            draw.text((pill_x1 + pill_pad, pill_y1 + pill_pad - 2), label_text, fill=(240, 245, 255), font=font)

    # Save output
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(str(out), "PNG", quality=95)
    return str(out.resolve())


def run_self_check():
    import tempfile
    import shutil

    temp_dir = Path(tempfile.mkdtemp(prefix="ref_stitch_test_"))
    try:
        colors = [(220, 50, 50), (50, 220, 50), (50, 50, 220), (220, 220, 50)]
        sample_paths = []
        for i, color in enumerate(colors):
            img = Image.new("RGB", (800, 800), color=color)
            d = ImageDraw.Draw(img)
            d.rectangle([100, 100, 700, 700], outline=(255, 255, 255), width=8)
            p = temp_dir / f"test_plate_{i+1}.png"
            img.save(p)
            sample_paths.append(str(p))

        test_out = temp_dir / "master_test_sheet.png"
        res = stitch_images(
            sample_paths,
            str(test_out),
            layout="2x2",
            canvas_w=1920,
            canvas_h=1080,
            labels=["01 FRONT", "02 BACK", "03 PROFILE", "04 SPREAD"]
        )

        assert Path(res).exists(), "Output file was not created"
        with Image.open(res) as out_img:
            assert out_img.size == (1920, 1080), f"Expected (1920, 1080), got {out_img.size}"

        print("[SUCCESS] Self-check passed! Reference sheet stitched and verified perfectly.")
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def main():
    args = parse_args()
    if args.test:
        run_self_check()
        return

    images = resolve_input_images(args.inputs)
    if not images:
        print("[ERROR] No input images found. Specify images with -i path1.png path2.png ... or place them in Assets/ReferenceSheets/Input/")
        sys.exit(1)

    print(f"Stitching {len(images)} images into {args.layout} grid layout...")
    out_file = stitch_images(
        images,
        args.output,
        layout=args.layout,
        canvas_w=args.canvas_width,
        canvas_h=args.canvas_height,
        gap=args.gap,
        padding=args.padding,
        bg_color=args.bg_color,
        labels=args.labels
    )
    print(f"[DONE] Reference sheet saved to: {out_file}")


if __name__ == "__main__":
    main()
