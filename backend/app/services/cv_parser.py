"""CV Parser service for extracting text from PDF and DOCX files."""
import io
from pathlib import Path
from typing import Optional

import fitz  # PyMuPDF
from docx import Document


class CVParser:
    """Parse CV/Resume files and extract raw text."""

    @staticmethod
    def parse_pdf(file_content: bytes) -> str:
        """Extract text from PDF file."""
        doc = fitz.open(stream=file_content, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text.strip()

    @staticmethod
    def parse_docx(file_content: bytes) -> str:
        """Extract text from DOCX file."""
        doc = Document(io.BytesIO(file_content))
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()

    @classmethod
    def parse(cls, file_content: bytes, filename: str) -> str:
        """Parse CV file based on extension."""
        ext = Path(filename).suffix.lower()

        if ext == ".pdf":
            return cls.parse_pdf(file_content)
        elif ext == ".docx":
            return cls.parse_docx(file_content)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Use PDF or DOCX.")

    @staticmethod
    def validate_file(file_content: bytes, filename: str) -> bool:
        """Validate file type and size."""
        ext = Path(filename).suffix.lower()
        if ext not in [".pdf", ".docx"]:
            return False
        if len(file_content) > 5 * 1024 * 1024:  # 5MB limit
            return False
        return True
