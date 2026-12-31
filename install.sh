#!/usr/bin/env bash
if ! command -v python3 >/dev/null 2>&1; then
  echo "Erro: Python 3 não encontrado."
  echo "Instale antes de continuar:"
  echo "  Arch/CachyOS:  sudo pacman -S python"
  echo "  Ubuntu/Debian: sudo apt install python3 python3-venv"
  echo "  Fedora:        sudo dnf install python3"
  exit 1
fi

set -e

APP_DIR="$(cd "$(dirname "$0")" && pwd)"
ICON_DIR="$HOME/.local/share/icons"
DESKTOP_DIR="$HOME/.local/share/applications"

echo "1. Criando ambiente virtual e instalando dependências..."
python3 -m venv "$APP_DIR/.venv"
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/requirements.txt"

echo "2. Criando pastas locais do sistema (se não existirem)..."
mkdir -p "$ICON_DIR" "$DESKTOP_DIR"

echo "3. Copiando ícone e criando atalho no menu..."
cp "$APP_DIR/icon.png" "$ICON_DIR/whatsapp-lavender.png"

cat > "$DESKTOP_DIR/whatsapp-lavender.desktop" <<EOF
[Desktop Entry]
Name=whatsapp-lavender
Comment=WhatsApp Web com tema Dark Lavender
Exec=$APP_DIR/.venv/bin/python $APP_DIR/main.py
Icon=$ICON_DIR/whatsapp-lavender.png
Terminal=false
Type=Application
Categories=Network;InstantMessaging;
StartupWMClass=whatsapp-lavender
EOF

update-desktop-database "$DESKTOP_DIR" 2>/dev/null || true
echo "Pronto! Procure por 'WhatsApp Lavender' no menu de aplicativos."