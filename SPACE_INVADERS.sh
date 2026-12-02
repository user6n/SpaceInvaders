#!/bin/bash


CARPETA=$(pwd)
EJECUTABLE="Main.py"


# 2. Comprobar que la carpeta existe
if [ ! -d "$CARPETA" ]; then
    echo "Error: no existe la carpeta '$CARPETA'"
    exit 1
fi

# Convertir a ruta absoluta (por si te pasan una ruta relativa)
CARPETA=$(cd "$CARPETA" && pwd)

RUTA_BIN="$CARPETA/$EJECUTABLE"

# 3. Comprobar que el ejecutable existe
if [ ! -f "$RUTA_BIN" ]; then
    echo "Error: no encuentro '$RUTA_BIN'"
    exit 1
fi

#4 comprobar que existe la carpeta
mkdir -p ~/.local/share/applications
DESTINO="$HOME/.local/share/applications/SpaceInvaders.desktop"
# 5. Crear el .desktop
cat > "$DESTINO" << 'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=SpaceInvaders
Comment=el juego
Exec=RUTA_BIN
Path=CARPETA
Icon=application-x-executable
Terminal=true
Categories=Game;
EOF
sed -i "s|RUTA_BIN|$RUTA_BIN|g" "$DESTINO"
sed -i "s|CARPETA|$CARPETA|g" "$DESTINO"
# 6. Dar permisos y refrescar caché
chmod +x "$RUTA_BIN"

update-desktop-database ~/.local/share/applications

