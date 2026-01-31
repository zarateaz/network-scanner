#!/bin/bash

# Script de instalación - Network Scanner
# Zarate AZ - zaratepkm.3@gmail.com

echo "=========================================="
echo "  Network Scanner - Instalación"
echo "  Zarate AZ"
echo "=========================================="
echo ""

# Detectar sistema operativo
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="Linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macOS"
else
    OS="Windows"
fi

echo "Sistema detectado: $OS"
echo ""

# Verificar Python
echo "[1/4] Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo "✓ Python $PYTHON_VERSION instalado"
else
    echo "✗ Python no encontrado"
    echo "Por favor, instala Python 3.8 o superior"
    exit 1
fi
echo ""

# Verificar Nmap
echo "[2/4] Verificando Nmap..."
if command -v nmap &> /dev/null; then
    NMAP_VERSION=$(nmap --version | head -n1)
    echo "✓ $NMAP_VERSION instalado"
else
    echo "✗ Nmap no encontrado"
    echo ""
    echo "Instalando Nmap..."
    
    if [[ "$OS" == "Linux" ]]; then
        if command -v apt-get &> /dev/null; then
            sudo apt-get update
            sudo apt-get install -y nmap
        elif command -v yum &> /dev/null; then
            sudo yum install -y nmap
        else
            echo "Por favor, instala Nmap manualmente"
            exit 1
        fi
    elif [[ "$OS" == "macOS" ]]; then
        if command -v brew &> /dev/null; then
            brew install nmap
        else
            echo "Por favor, instala Homebrew o Nmap manualmente"
            exit 1
        fi
    fi
fi
echo ""

# Crear entorno virtual
echo "[3/4] Creando entorno virtual..."
if [ -d "venv" ]; then
    echo "✓ Entorno virtual ya existe"
else
    python3 -m venv venv
    echo "✓ Entorno virtual creado"
fi
echo ""

# Activar entorno virtual e instalar dependencias
echo "[4/4] Instalando dependencias..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "  ✓ Instalación completada exitosamente"
echo "=========================================="
echo ""
echo "Para usar el escáner:"
echo ""
echo "  1. Activar entorno virtual:"
if [[ "$OS" == "Windows" ]]; then
    echo "     venv\\Scripts\\activate"
else
    echo "     source venv/bin/activate"
fi
echo ""
echo "  2. Ejecutar el escáner:"
echo "     python network_scanner.py <TARGET>"
echo ""
echo "Ejemplo:"
echo "  python network_scanner.py 192.168.1.0/24"
echo ""
echo "Para más información, consulta el README.md"
echo ""
