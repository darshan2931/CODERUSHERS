"""CV Parser service for extracting text from PDF and DOCX files."""
import io
from pathlib import Path

import fitz
from docx import Document


class CVParser:
    @staticmethod
    def parse_pdf(file_content: bytes) -> str:
        with fitz.open(stream=file_content, filetype="pdf") as doc:
            text = ""
            for page in doc:
                text += page.get_text()
        return text.strip()

    @staticmethod
    def parse_docx(file_content: bytes) -> str:
        doc = Document(io.BytesIO(file_content))
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()

    @classmethod
    def parse(cls, file_content: bytes, filename: str) -> str:
        ext = Path(filename).suffix.lower()
        if ext == ".pdf":
            return cls.parse_pdf(file_content)
        elif ext == ".docx":
            return cls.parse_docx(file_content)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Use PDF or DOCX.")

    @staticmethod
    def validate_file(file_content: bytes, filename: str) -> bool:
        ext = Path(filename).suffix.lower()
        if ext not in [".pdf", ".docx"]:
            return False
        if len(file_content) > 5 * 1024 * 1024:
            return False
        return True
