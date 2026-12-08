
# PencilArt

PencilArt is a simple and useful Python library
that converts ordinary images into pencil sketches.

It uses OpenCV image processing techniques to
create a pencil drawing effect from photographs.

## Installation

Install the library using pip:

```bash
pip install pencilart
```

## Usage

Import the library:

```python
import pencilart
```

Convert an image into a pencil sketch:

```python
result = pencilart.sketch("image.jpg")

print("Sketch saved at:", result)
```

## Custom Output Folder

You can also choose where to save the sketch:

```python
import pencilart

result = pencilart.sketch(
    "nature.jpg",
    output_dir="MySketches"
)

print(result)
```

## Features

- Converts images into pencil sketches.
- Supports different image formats.
- Automatically creates an output folder.
- Saves sketches in the Pictures folder by default.
- Allows custom output locations.
- Keeps original images unchanged.

## Requirements

- Python 3.9 or above
- OpenCV

## Technologies Used

- Python
- OpenCV
- OS and pathlib

---

## Developed By

**Done by Pawan**

PencilArt - Python Image Processing Library
