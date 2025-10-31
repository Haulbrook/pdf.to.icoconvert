# Image to ICO Converter

A simple Python tool to convert images (PNG, JPG, etc.) to ICO format with customizable dimensions.

## Features

- Convert any image format supported by Pillow to ICO
- Specify custom ICO dimensions (16x16, 32x32, 48x48, 64x64, 128x128, 256x256)
- Automatic RGBA conversion for transparency support
- High-quality LANCZOS resampling for resizing
- Command-line interface for easy automation

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd pdf.to.icoconvert
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Convert an image to ICO format (default 256x256):
```bash
python convert_to_ico.py input_image.png
```

This will create `input_image.ico` in the current directory.

### Specify Output File

```bash
python convert_to_ico.py input_image.png -o my_icon.ico
```

### Custom Size

```bash
python convert_to_ico.py input_image.png -s 128
```

Available sizes: 16, 32, 48, 64, 128, 256

### Full Example

```bash
python convert_to_ico.py Google_Sheets_Logo_512px.png -o Google_Sheets_Logo.ico -s 256
```

## Python API

You can also use the converter in your own Python scripts:

```python
from convert_to_ico import convert_image_to_ico

# Convert with default size (256x256)
convert_image_to_ico("input.png", "output.ico")

# Convert with custom size
convert_image_to_ico("input.png", "output.ico", size=128)
```

## Command-Line Options

```
positional arguments:
  input                 Input image file (PNG, JPG, etc.)

optional arguments:
  -h, --help            Show help message and exit
  -o, --output OUTPUT   Output ICO file (default: input_name.ico)
  -s, --size SIZE       ICO size in pixels (choices: 16, 32, 48, 64, 128, 256; default: 256)
```

## Requirements

- Python 3.6+
- Pillow 10.0.0+

## License

MIT License
