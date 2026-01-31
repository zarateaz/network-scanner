# 🚀 Guía de Inicio Rápido - Network Scanner

## Instalación en 3 Pasos

### 1️⃣ Clonar el Repositorio
```bash
git clone https://github.com/zarate-az/network-scanner.git
cd network-scanner
```

### 2️⃣ Ejecutar Script de Instalación
```bash
# Linux/macOS
chmod +x install.sh
./install.sh

# Windows
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3️⃣ Ejecutar Demo
```bash
# Activar entorno virtual
source venv/bin/activate  # Linux/macOS
# o
venv\Scripts\activate     # Windows

# Ejecutar demo
python demo.py
```

## Primeros Pasos

### Escaneo Básico
```bash
# Escanear un solo host
python network_scanner.py 192.168.1.1

# Escanear una red completa
python network_scanner.py 192.168.1.0/24
```

### Ver Opciones Disponibles
```bash
python network_scanner.py --help
```

### Ejemplos Rápidos

**Escaneo rápido:**
```bash
python network_scanner.py 192.168.1.0/24 -a "-F -T4"
```

**Escaneo completo:**
```bash
python network_scanner.py 192.168.1.0/24 -a "-p- -A -T4"
```

**Guardar con nombre personalizado:**
```bash
python network_scanner.py 192.168.1.0/24 -o mi_escaneo
```

## Estructura de Archivos Generados

Después de un escaneo, obtendrás:

```
network_scan.json    # Datos técnicos completos
network_scan.pdf     # Reporte visual profesional
```

## Consejos Importantes

⚠️ **Siempre ten autorización antes de escanear una red**

✅ **Usa `-F` para escaneos rápidos en redes grandes**

✅ **Revisa el PDF para un análisis visual fácil**

✅ **Usa el JSON para procesamiento automatizado**

## Próximos Pasos

1. Lee el [README.md](README.md) completo
2. Explora ejemplos avanzados en la documentación
3. Personaliza el archivo `config.ini`
4. Contribuye al proyecto en GitHub

## Soporte

- 📧 Email: zaratepkm.3@gmail.com
- 🐙 GitHub: [github.com/zarate-az](https://github.com/zarate-az)

---
**¡Feliz escaneo! 🔍**
