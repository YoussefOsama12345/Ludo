
"""
Asset loader for the Ludo game using Tkinter.
Handles loading and caching of images.
"""

import os
from tkinter import PhotoImage

class AssetLoader:
    """Class for loading and caching images in memory."""

    def __init__(self, assets_dir: str = "assets") -> None:
        """
        Initialize the asset loader.
        """
        
        self.assets_dir = assets_dir
        self.cache = {}

    def load_image(self, filename: str) -> PhotoImage:
        """
        Load an image and return it as a Tkinter PhotoImage.
        If the image is already loaded, return it from the cache.
        """

        if filename in self.cache:
            return self.cache[filename]

        path = os.path.join(self.assets_dir, filename)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Image not found: {path}")

        img = PhotoImage(file=path)
        self.cache[filename] = img
        return img

    def preload_images(self, filenames: list[str]) -> None:
        """
        Preload multiple images into the cache.
        """

        for name in filenames:
            self.load_image(name)
