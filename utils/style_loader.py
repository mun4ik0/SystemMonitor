from pathlib import Path
def load_stylesheet() -> str:
    base_path = Path(__file__).resolve().parent.parent
    qss_file_path = base_path / "styles" / "style.qss"
    if qss_file_path.is_file():
        return qss_file_path.read_text(encoding="utf-8")
    return ""
