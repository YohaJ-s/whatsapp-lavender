from PyQt6.QtGui import QGuiApplication
import time
from pathlib import Path
import webview

app_name = "Whatsapp Lavender"
target_url = "https://web.whatsapp.com/"
theme_file = Path(__file__).parent / "lavender.css"

firefox_user_agent = (
    "Mozilla/5.0 (X11; Linux x86_64; rv:134.0) "
    "Gecko/20100101 Firefox/134.0"
)

def apply_theme():
    time.sleep(2)
    if not theme_file.exists():
        print(f"Theme file not found: {theme_file}")
        return
    
    css_code = theme_file.read_text(encoding="utf-8")
    window.load_css(css_code)
    print("Dark Lavender theme applied!")
    
window = webview.create_window(
    title=app_name, 
    url=target_url, 
    width=1200, 
    height=800
)

window.events.loaded += apply_theme

QGuiApplication.setDesktopFileName("whatsapp-lavender")
webview.start(
    user_agent=firefox_user_agent,
    private_mode=False,
    debug=False
)