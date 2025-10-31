#!/usr/bin/env python3
"""
Image to ICO Converter
Converts images (PNG, JPG, etc.) to ICO format with specified dimensions.
"""

import sys
import argparse
from pathlib import Path
from PIL import Image


def convert_image_to_ico(input_path, output_path, size=256):
    """
    Convert an image to ICO format.

    Args:
        input_path: Path to the input image file
        output_path: Path to save the ICO file
        size: Size in pixels for the ICO (default: 256)

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Open the image
        img = Image.open(input_path)

        # Convert to RGBA if not already
        if img.mode != 'RGBA':
            img = img.convert('RGBA')

        # Resize to specified dimensions
        img = img.resize((size, size), Image.Resampling.LANCZOS)

        # Save as ICO
        img.save(output_path, format="ICO")

        return True

    except FileNotFoundError:
        print(f"Error: Input file '{input_path}' not found.", file=sys.stderr)
        return False
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Convert images to ICO format"
    )
    parser.add_argument(
        "input",
        help="Input image file (PNG, JPG, etc.)"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output ICO file (default: input_name.ico)"
    )
    parser.add_argument(
        "-s", "--size",
        type=int,
        default=256,
        choices=[16, 32, 48, 64, 128, 256],
        help="ICO size in pixels (default: 256)"
    )

    args = parser.parse_args()

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        input_stem = Path(args.input).stem
        output_path = f"{input_stem}.ico"

    # Convert
    print(f"Converting '{args.input}' to '{output_path}' (size: {args.size}x{args.size})...")

    if convert_image_to_ico(args.input, output_path, args.size):
        print(f"✓ Successfully saved as: {output_path}")
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
