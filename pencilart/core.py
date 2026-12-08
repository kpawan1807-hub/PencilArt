
import cv2
from pathlib import Path


def sketch(image_path, output_dir=None):
    """
    Convert any image into a pencil sketch.

    Parameters:
        image_path: Path of the input image.
        output_dir: Optional folder to save the sketch.

    Returns:
        Location of the generated pencil sketch.
    """

    image_path = Path(image_path)

    # Read the image
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Convert image into grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image
    inverted = 255 - gray

    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(
        inverted, (21, 21), 0
    )

    # Invert the blurred image
    inverted_blur = 255 - blurred

    # Create pencil sketch
    result = cv2.divide(
        gray, inverted_blur, scale=256
    )

    # Select Pictures folder
    if output_dir is None:
        output_dir = (
            Path.home()
            / "Pictures"
            / "Pencil_Sketches"
        )

    output_dir = Path(output_dir)

    # Create folder if it does not exist
    output_dir.mkdir(
        parents=True, exist_ok=True
    )

    # Generate output filename
    output_path = output_dir / (
        image_path.stem + "_sketch.png"
    )

    # Save the pencil sketch
    success = cv2.imwrite(
        str(output_path), result
    )

    if not success:
        raise OSError("Unable to save sketch.")

    return output_path
