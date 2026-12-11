"""Factory: choose the Document class by file extension. New formats are registered, not hard-coded."""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from smart_docs.document import Document
from smart_docs.ocr import OcrEngine
from smart_docs.ocr import TesseractAdapter
from smart_docs.document import ImageDocument, TextDocument

Creator = Callable[[Path], Document]


class DocumentFactory:
    """.txt/.md -> TextDocument; .png/.jpg/.jpeg/.tif/.tiff -> ImageDocument with the factory's OCR
    (TesseractAdapter if none is given); anything else -> ValueError.

    TODO: implement. Use a registry (extension -> creator) instead of an if/elif chain.
    """

    def __init__(self, ocr: OcrEngine | None = None):
        self._ocr = ocr if ocr is not None else TesseractAdapter()
        self._registry: dict[str, Creator] = {}
        for extension in (".txt", ".md"):
            self.register(extension, lambda path: TextDocument(path))
        for extension in (".png", ".jpg", ".jpeg", ".tif", ".tiff"):
            self.register(extension, lambda path: ImageDocument(path, self._ocr))

    def register(self, extension: str, creator: Creator) -> None:
        normalized = extension.lower()
        if not normalized.startswith("."):
            normalized = "." + normalized
        self._registry[normalized] = creator

    def create(self, path: str | Path) -> Document:
        file_path = Path(path)
        creator = self._registry.get(file_path.suffix.lower())
        if creator is None:
            raise ValueError(f"Unsupported document extension: {file_path.suffix}")
        return creator(file_path)
