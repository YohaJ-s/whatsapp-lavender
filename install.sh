#!/usr/bin/env bash
set -e

if ! command -v python3 >/dev/null 2>&1; then
  echo "Erro: Python 3 não encontrado. Instale com: sudo pacman -S --needed python"
  exit 1
fi

APP_DIR="$(cd "$(dirname "$0")" && pwd)"
ICON_DIR="$HOME/.local/share/icons"
DESKTOP_DIR="$HOME/.local/share/applications"

python3 -m venv "$APP_DIR/.venv"
"$APP_DIR/.venv/bin/python" -m pip install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements.txt"

mkdir -p "$ICON_DIR" "$DESKTOP_DIR"
cp "$APP_DIR/icon.png" "$ICON_DIR/whatsapp-lavender.png"

cat > "$DESKTOP_DIR/whatsapp-lavender.desktop" <<EOF
[Desktop Entry]
Name=WhatsApp Lavender
Comment=WhatsApp Web com tema Dark Lavender
Exec="$APP_DIR/.venv/bin/python" "$APP_DIR/main.py"
Icon=$ICON_DIR/whatsapp-lavender.png
Terminal=false
Type=Application
Categories=Network;InstantMessaging;
StartupWMClass=whatsapp-lavender
EOF

update-desktop-database "$DESKTOP_DIR" 2>/dev/null || true
echo "Pronto! Procure por 'WhatsApp Lavender' no menu de aplicativos."