# 🔍 Network Scanner - Escáner de Redes Profesional

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Nmap](https://img.shields.io/badge/Nmap-Required-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

**Herramienta profesional de escaneo de redes con generación automática de reportes PDF detallados**

[Características](#-características) • [Instalación](#-instalación) • [Uso](#-uso) • [Ejemplos](#-ejemplos) • [Contribuir](#-contribuir)

</div>

---

## 📋 Descripción

Network Scanner es una herramienta profesional desarrollada en Python que utiliza Nmap para realizar escaneos exhaustivos de redes y generar reportes PDF visualmente atractivos y altamente detallados. Ideal para administradores de sistemas, profesionales de ciberseguridad y entusiastas de la seguridad de redes.

## ✨ Características

### 🎯 Escaneo Avanzado
- ✅ Detección automática de hosts activos
- ✅ Identificación de puertos abiertos, cerrados y filtrados
- ✅ Detección de servicios y versiones
- ✅ Identificación de sistemas operativos
- ✅ Ejecución de scripts NSE (Nmap Scripting Engine)
- ✅ Detección de direcciones MAC y fabricantes

### 📊 Reportes Profesionales
- ✅ PDFs con diseño profesional y visualmente atractivos
- ✅ Gráficos estadísticos (pastel y barras)
- ✅ Resumen ejecutivo con análisis de riesgo
- ✅ Tablas detalladas de hosts y puertos
- ✅ Recomendaciones de seguridad personalizadas
- ✅ Exportación a JSON para análisis adicional

### 🎨 Diseño del PDF
- Portada profesional con información del escaneo
- Encabezados y pies de página personalizados
- Códigos de color para diferentes niveles de alerta
- Numeración de páginas automática
- Tablas organizadas y fáciles de leer
- Iconos y elementos visuales

## 🚀 Instalación

### Prerequisitos

1. **Python 3.8 o superior**
   ```bash
   python --version
   ```

2. **Nmap** (requerido)
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt-get update
   sudo apt-get install nmap
   ```
   
   **macOS:**
   ```bash
   brew install nmap
   ```
   
   **Windows:**
   - Descargar desde [https://nmap.org/download.html](https://nmap.org/download.html)

### Instalación del proyecto

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/zarate-az/network-scanner.git
   cd network-scanner
   ```

2. **Crear entorno virtual (recomendado):**
   ```bash
   python -m venv venv
   
   # Activar en Linux/macOS:
   source venv/bin/activate
   
   # Activar en Windows:
   venv\Scripts\activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Uso

### Sintaxis Básica

```bash
python network_scanner.py [TARGET] [OPCIONES]
```

### Opciones Disponibles

```
Argumentos posicionales:
  target                IP o rango de IPs a escanear

Opciones:
  -h, --help           Mostrar ayuda
  -a, --arguments      Argumentos personalizados de Nmap (default: -sV -sC -O)
  -o, --output         Nombre base para archivos de salida (default: network_scan)
  --json-only          Generar solo JSON, sin PDF
```

### Argumentos de Nmap Comunes

| Argumento | Descripción |
|-----------|-------------|
| `-sV` | Detectar versiones de servicios |
| `-sC` | Ejecutar scripts por defecto |
| `-O` | Detectar sistema operativo |
| `-A` | Escaneo agresivo (OS + versión + scripts + traceroute) |
| `-p-` | Escanear todos los 65535 puertos |
| `-F` | Escaneo rápido (top 100 puertos) |
| `-T4` | Velocidad de escaneo (0-5, siendo 5 el más rápido) |
| `--script=<scripts>` | Ejecutar scripts NSE específicos |

## 💡 Ejemplos

### 1. Escaneo Básico de un Host

```bash
python network_scanner.py 192.168.1.1
```

### 2. Escanear una Red Completa

```bash
python network_scanner.py 192.168.1.0/24
```

### 3. Escaneo Rápido con Nombre Personalizado

```bash
python network_scanner.py 192.168.1.0/24 -a "-F -T4" -o escaneo_rapido
```

### 4. Escaneo Completo de Todos los Puertos

```bash
python network_scanner.py 192.168.1.100 -a "-p- -sV -sC -O -T4"
```

### 5. Escaneo con Scripts Específicos

```bash
python network_scanner.py 192.168.1.1 -a "--script=vuln,exploit"
```

### 6. Escaneo de Rango de IPs

```bash
python network_scanner.py 192.168.1.1-50
```

### 7. Solo Generar JSON (sin PDF)

```bash
python network_scanner.py 192.168.1.0/24 --json-only
```

## 📁 Estructura del Proyecto

```
network-scanner/
│
├── network_scanner.py      # Script principal
├── pdf_generator.py        # Generador de reportes PDF
├── requirements.txt        # Dependencias
├── README.md              # Documentación
├── LICENSE                # Licencia MIT
├── .gitignore            # Archivos ignorados por Git
│
├── examples/             # Ejemplos de reportes
│   ├── example_report.pdf
│   └── example_scan.json
│
└── docs/                 # Documentación adicional
    ├── INSTALLATION.md
    └── ADVANCED_USAGE.md
```

## 📊 Salida del Programa

El escáner genera dos archivos:

1. **`nombre.json`** - Resultados completos en formato JSON
   - Fácil de procesar programáticamente
   - Incluye todos los detalles técnicos
   - Útil para análisis automatizados

2. **`nombre.pdf`** - Reporte profesional en PDF
   - Portada con información del escaneo
   - Resumen ejecutivo con métricas clave
   - Gráficos estadísticos visuales
   - Detalles completos de cada host
   - Recomendaciones de seguridad

## 🔒 Consideraciones de Seguridad

⚠️ **IMPORTANTE:**

- **Solo escanee redes que sean de su propiedad o para las cuales tenga autorización explícita**
- Escanear redes sin permiso puede ser ilegal en muchas jurisdicciones
- Use esta herramienta de manera ética y responsable
- El autor no se hace responsable del uso indebido de esta herramienta

### Uso Ético

Esta herramienta está diseñada para:
- ✅ Auditorías de seguridad autorizadas
- ✅ Administración de redes propias
- ✅ Investigación y educación en entornos controlados
- ✅ Pruebas de penetración con permiso escrito

## 🛠️ Requisitos del Sistema

| Componente | Mínimo | Recomendado |
|------------|--------|-------------|
| Python | 3.8 | 3.10+ |
| RAM | 512 MB | 1 GB+ |
| CPU | 1 core | 2+ cores |
| Nmap | 7.0 | 7.90+ |
| SO | Linux, macOS, Windows | Ubuntu 20.04+ |

## 🐛 Solución de Problemas

### Error: "Nmap no está instalado"
```bash
# Verificar instalación
nmap --version

# Instalar según tu sistema operativo
# Ver sección de Instalación
```

### Error: "Permission denied"
```bash
# Algunos escaneos requieren privilegios de root/administrador
sudo python network_scanner.py 192.168.1.0/24
```

### Error: "Module not found"
```bash
# Instalar dependencias
pip install -r requirements.txt
```

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Si deseas mejorar este proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

### Áreas de Contribución

- 🐛 Reportar bugs
- ✨ Proponer nuevas características
- 📝 Mejorar documentación
- 🌐 Traducir a otros idiomas
- 🎨 Mejorar diseño del PDF
- ⚡ Optimizar rendimiento

## 📝 Changelog

### v1.0.0 (2025-01-31)
- ✨ Lanzamiento inicial
- ✅ Escaneo completo de redes con Nmap
- ✅ Generación de reportes PDF profesionales
- ✅ Exportación a JSON
- ✅ Detección de OS y servicios
- ✅ Gráficos estadísticos
- ✅ Recomendaciones de seguridad

## 📄 Licencia

Este proyecto está licenciado bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.

## 👤 Autor

**Zarate AZ**

- 📧 Email: zaratepkm.3@gmail.com
- 🐙 GitHub: [@zarate-az](https://github.com/zarate-az)

## 🌟 Agradecimientos

- Proyecto Nmap por su increíble herramienta de escaneo
- Comunidad de Python por las excelentes librerías
- ReportLab por facilitar la generación de PDFs

## 📚 Referencias

- [Nmap Official Documentation](https://nmap.org/docs.html)
- [Python-nmap Documentation](https://xael.org/pages/python-nmap-en.html)
- [ReportLab Documentation](https://www.reportlab.com/docs/reportlab-userguide.pdf)

---

<div align="center">

**⭐ Si este proyecto te resulta útil, considera darle una estrella en GitHub ⭐**

Hecho con ❤️ por Zarate AZ

</div>
