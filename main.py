import inspect
import os
from pathlib import Path

os.environ.setdefault("QT_API", "pyqt6")
os.environ.setdefault(
    "QTWEBENGINE_CHROMIUM_FLAGS",
    "--disable-blink-features=AutomationControlled",
)

import webview
from PyQt6.QtGui import QGuiApplication

WHATSAPP_URL = "https://web.whatsapp.com/"
APP_ID = "whatsapp-lavender"

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

BASE_DIR = Path(__file__).resolve().parent
CSS_PATH = BASE_DIR / "lavender.css"
ICON_PATH = BASE_DIR / "icon.png"

XDG_DATA_HOME = Path(
    os.environ.get("XDG_DATA_HOME") or (Path.home() / ".local" / "share")
)
DATA_DIR = XDG_DATA_HOME / APP_ID
DATA_DIR.mkdir(parents=True, exist_ok=True)


def _apply_css_native(window: webview.Window, css_text: str) -> bool:
    """Tenta aplicar CSS usando API nativa do pywebview sem JS/eval."""
    load_css = getattr(window, "load_css", None)
    if callable(load_css):
        try:
            load_css(css_text)
            return True
        except Exception as exc:
            print(f"[whatsapp-lavender] aviso ao aplicar CSS via load_css: {exc}")
    return False


def main() -> None:
    window = webview.create_window(
        title="WhatsApp Lavender",
        url=WHATSAPP_URL,
        width=1200,
        height=800,
        min_size=(800, 600),
        background_color="#0e0d12",
    )

    def on_loaded() -> None:
        if not CSS_PATH.is_file():
            print(f"[whatsapp-lavender] CSS nao encontrado em: {CSS_PATH}")
            return

        css_text = CSS_PATH.read_text(encoding="utf-8")
        applied = _apply_css_native(window, css_text)
        if not applied:
            print(
                "[whatsapp-lavender] load_css indisponivel neste backend; "
                "CSS nao injetado para evitar bloqueio de CSP."
            )

    window.events.loaded += on_loaded

    QGuiApplication.setDesktopFileName(APP_ID)

    start_kwargs = {
        "gui": "qt",
        "private_mode": False,
        "storage_path": str(DATA_DIR),
        "icon": str(ICON_PATH) if ICON_PATH.is_file() else None,
    }

    if "user_agent" in inspect.signature(webview.start).parameters:
        start_kwargs["user_agent"] = USER_AGENT

    webview.start(**start_kwargs)


if __name__ == "__main__":
    main()