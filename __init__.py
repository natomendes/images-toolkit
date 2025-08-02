class ImageHandler:
    """A class to handle image loading, processing, and saving."""

    def __init__(self, image_path: str):
        """
        Initializes the ImageHandler with a path to an image.

        Args:
            image_path (str): The file path to the image.
        """
        # These are INSTANCE attributes, unique to each object.
        if not isinstance(image_path, str):
            raise ValueError("image_path must be a string.")
        if not image_path:
            raise ValueError("image_path cannot be an empty string.")
        self.image_path: str = image_path
        self.image = None

    def process_image(self):  
        """Converts the image to grayscale and saves it."""
        try:
            print(f"Processing image at {self.image_path}...")
            from PIL import Image
            import os

            # Open the image using PIL
            self.image = Image.open(self.image_path)
            grayscale_image = self.image.convert("L")  # Convert to grayscale

            # Prepare output path
            output_dir = "grayscale"
            os.makedirs(output_dir, exist_ok=True)
            output_path = os.path.join(output_dir, os.path.basename(self.image_path))

            # Save the grayscale image
            grayscale_image.save(output_path)
            print(f"Grayscale image saved successfully to {output_path}.")

            # Save to black and white
            bw_image = self.image.convert("1")  # Convert to black and white
            output_dir = "black_and_white"
            os.makedirs(output_dir, exist_ok=True)
            bw_output_path = os.path.join(output_dir, os.path.basename(self.image_path))
            bw_image.save(bw_output_path)
            print(f"Black and white image saved successfully to {bw_output_path}.")
        except FileNotFoundError:
            print(f"Error: The file at {self.image_path} was not found.")
            return None
        except Exception as e:
            print(f"An error occurred while processing the image: {e}")
            return None


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Process an image.")
    parser.add_argument("image_path", type=str, help="The path to the image file.")
    args = parser.parse_args()

    handler = ImageHandler(image_path=args.image_path)
    handler.process_image()
