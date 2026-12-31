# WhatsApp Lavender

Wrapper desktop nativo para Linux do **WhatsApp Web**, tenha o WhatsApp indexado como programa próprio, com o tema **Lavender**, elaborado mesclando diferentes tons de roxo e cinza.

A transformação e aplicação do tema acontece via a sobreposição no **CSS** do próprio WhatsApp Web, que roda em um cliente Chromium para maior compatibilidade (`pywebview` + `QtWebEngine`), com a aplicação sendo baseada em **Python**.

O projeto se trata de algo simples, surgiu da escassez de aplicativos direto ao ponto envolvendo o uso do WhatsApp no Linux mesclado a uma necessidade pessoal de customização.

## Compatibilidade (CachyOS, Arch Linux e derivadas)

Este método é indicado para **CachyOS e distribuições derivadas do Arch Linux** que compartilham o ecossistema `pacman` / `PKGBUILD`:

Obs: Isso é relacionado somente a compatibilidade, a instalação pelo pacman e paru ainda está em análise.

* **Arch Linux:** Suporte oficial e direto às ferramentas e repositórios de apps, `PKGBUILD` e ao AUR.
* **CachyOS:** Base de testes, repositórios otimizados, compatibilidade e helpers como `paru`.
* **EndeavourOS:** Muito próxima do Arch, com acesso direto ao repositório AUR e ferramentas do `pacman`.
* **Garuda Linux:** Derivada do Arch com suporte a `PKGBUILD/AUR` (variações de tema podem gerar conflitos).
* **Manjaro:** Compatível em teoria quando instalado por `PKGBUILD`, mas com atraso nos repositórios estáveis, que podem alterar versões de dependências Qt/WebEngine.
* **Artix Linux:** Derivada do Arch sem `systemd` (init próprio), o app roda, mas integrações de desktop podem variar e causar erros.

## Dependências (Arch / derivadas)

* `python`
* `python-pyqt6`
* `python-pyqt6-webengine`
* `python-pywebview`
* `python-qtpy`
* `hicolor-icon-theme`

## Como instalar via GitClone+Install.sh

Obs: Abra o terminal ou console local com acesso a internet, copie e cole os comandos utilizando Ctrl+Shift+V.

1. Comando - Instale o Git e as dependências:
   ```bash
   sudo pacman -S --needed git python python-pyqt6 python-pyqt6-webengine python-pywebview python-qtpy hicolor-icon-theme
   ```

2. Comando - Baixa o repositório em `~/.local/opt/...`, entra na pasta e executa o instalador:
   ```bash
   mkdir -p ~/.local/opt
   git clone https://github.com/YohaJ-s/whatsapp-lavender.git ~/.local/opt/whatsapp-lavender
   cd ~/.local/opt/whatsapp-lavender
   chmod +x install.sh
   ./install.sh
   cd ~
   ```

3. Ao finalizar, procure por **WhatsApp Lavender** no menu de aplicativos.

### Para desinstalar de forma limpa o aplicativo:
```bash
rm -rf ~/.local/opt/whatsapp-lavender ~/.local/share/whatsapp-lavender ~/.local/share/applications/whatsapp-lavender.desktop ~/.local/share/icons/whatsapp-lavender.png
```

## Problemas Conhecidos (Whatsapp Web - Linux)

Alguns comportamentos abaixo são limitações do próprio **WhatsApp Web** rodando em `QtWebEngine` (Chromium) no Linux e não do aplicativo:

* **Figurinhas (*stickers*) não carregam:** no ínicio da sua sessão pacotes recém-carregados podem demorar a renderizar, abra a aba de figurinhas, as próximas enviadas após o login devem carregar normalmente.
* **Recarregamentos espontâneos (*reloads*) e sessão:** o WhatsApp Web pode recarregar a página sozinho após inatividade ou atualizações internas do WebApp. Em sessões baseadas em `QtWebEngine`, isso pode exigir novamente scannear o QR Code ou limpar o cache local.
* **Wayland vs. X11:** em ambientes Wayland, o `QtWebEngine` pode apresentar glitches gráficos ou problemas de renderização. Se isso ocorrer, pode forçar o ínicio da aplicação com X11: `QT_QPA_PLATFORM=xcb python main.py`.



### **Agradeço** e espero ter ajudado, se quiser e puder contribuir com o projeto entre em contato direto pelo GitHub.
