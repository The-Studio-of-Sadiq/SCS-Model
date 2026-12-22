"""Build TTE_Model_Paper_v4.docx from TTE_paper_v4.md, with the styling of build_docx_v3.py."""
import tempfile
from pathlib import Path

import build_docx_v3 as b

b.MD = b.HERE / "TTE_paper_v4.md"
b.OUT = b.HERE / "TTE_Model_Paper_v4.docx"
b.REF = Path(tempfile.mkdtemp()) / "reference.docx"

if __name__ == "__main__":
    b.main()
