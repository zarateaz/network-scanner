#!/usr/bin/env python3
"""
Demo Script - Network Scanner
Genera un reporte de ejemplo sin necesidad de ejecutar un escaneo real
Autor: zaratepkm.3@gmail.com
"""

import datetime
from pdf_generator import PDFReportGenerator


def create_demo_data():
    """Crea datos de ejemplo para demostración"""
    
    demo_results = {
        'scan_info': {
            'command': 'nmap -sV -sC -O 192.168.1.0/24',
            'scaninfo': {'tcp': {'method': 'syn', 'services': '1-1000'}},
            'start_time': datetime.datetime.now(),
            'target': '192.168.1.0/24'
        },
        'hosts': [
            {
                'ip': '192.168.1.1',
                'hostname': 'router.local',
                'state': 'up',
                'mac_address': '00:11:22:33:44:55',
                'vendor': 'Cisco Systems',
                'os': [
                    {'name': 'Linux 4.15 - 5.6', 'accuracy': '95'}
                ],
                'ports': [
                    {
                        'port': 22,
                        'state': 'open',
                        'service': 'ssh',
                        'product': 'OpenSSH',
                        'version': '8.2p1',
                        'extrainfo': 'Ubuntu Linux',
                        'cpe': 'cpe:/o:linux:linux_kernel',
                        'scripts': {}
                    },
                    {
                        'port': 80,
                        'state': 'open',
                        'service': 'http',
                        'product': 'nginx',
                        'version': '1.18.0',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 443,
                        'state': 'open',
                        'service': 'https',
                        'product': 'nginx',
                        'version': '1.18.0',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                ]
            },
            {
                'ip': '192.168.1.10',
                'hostname': 'server.local',
                'state': 'up',
                'mac_address': 'AA:BB:CC:DD:EE:FF',
                'vendor': 'Dell Inc.',
                'os': [
                    {'name': 'Microsoft Windows Server 2019', 'accuracy': '98'}
                ],
                'ports': [
                    {
                        'port': 135,
                        'state': 'open',
                        'service': 'msrpc',
                        'product': 'Microsoft Windows RPC',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 139,
                        'state': 'open',
                        'service': 'netbios-ssn',
                        'product': 'Microsoft Windows netbios-ssn',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 445,
                        'state': 'open',
                        'service': 'microsoft-ds',
                        'product': 'Microsoft Windows Server 2008 R2',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 3389,
                        'state': 'open',
                        'service': 'ms-wbt-server',
                        'product': 'Microsoft Terminal Services',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                ]
            },
            {
                'ip': '192.168.1.20',
                'hostname': 'workstation.local',
                'state': 'up',
                'mac_address': '11:22:33:44:55:66',
                'vendor': 'HP Inc.',
                'os': [
                    {'name': 'Microsoft Windows 10', 'accuracy': '92'}
                ],
                'ports': [
                    {
                        'port': 135,
                        'state': 'open',
                        'service': 'msrpc',
                        'product': 'Microsoft Windows RPC',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 445,
                        'state': 'open',
                        'service': 'microsoft-ds',
                        'product': 'Windows 10',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                ]
            },
            {
                'ip': '192.168.1.50',
                'hostname': 'database.local',
                'state': 'up',
                'mac_address': 'FF:EE:DD:CC:BB:AA',
                'vendor': 'VMware, Inc.',
                'os': [
                    {'name': 'Linux 3.2 - 4.9', 'accuracy': '94'}
                ],
                'ports': [
                    {
                        'port': 22,
                        'state': 'open',
                        'service': 'ssh',
                        'product': 'OpenSSH',
                        'version': '7.4',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 3306,
                        'state': 'open',
                        'service': 'mysql',
                        'product': 'MySQL',
                        'version': '5.7.33',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 5432,
                        'state': 'open',
                        'service': 'postgresql',
                        'product': 'PostgreSQL',
                        'version': '12.5',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                ]
            },
            {
                'ip': '192.168.1.100',
                'hostname': 'printer.local',
                'state': 'up',
                'mac_address': '12:34:56:78:9A:BC',
                'vendor': 'Hewlett Packard',
                'os': [],
                'ports': [
                    {
                        'port': 80,
                        'state': 'open',
                        'service': 'http',
                        'product': 'HP LaserJet httpd',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 515,
                        'state': 'open',
                        'service': 'printer',
                        'product': '',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                    {
                        'port': 9100,
                        'state': 'open',
                        'service': 'jetdirect',
                        'product': '',
                        'version': '',
                        'extrainfo': '',
                        'cpe': '',
                        'scripts': {}
                    },
                ]
            },
        ],
        'summary': {
            'total_hosts': 5,
            'hosts_up': 5,
            'hosts_down': 0,
            'total_ports': 18,
            'open_ports': 18,
            'closed_ports': 0,
            'filtered_ports': 0
        }
    }
    
    return demo_results


def main():
    """Función principal del demo"""
    print("="*60)
    print("🎭 NETWORK SCANNER - MODO DEMO")
    print("="*60)
    print("Generando reporte de ejemplo...")
    print("")
    
    # Crear datos de ejemplo
    demo_data = create_demo_data()
    
    # Generar PDF
    print("📄 Creando PDF de demostración...")
    pdf_generator = PDFReportGenerator(demo_data)
    pdf_generator.generate_report("demo_report.pdf")
    
    print("")
    print("✅ ¡Demo completado!")
    print("📊 Archivo generado: demo_report.pdf")
    print("")
    print("Este es un ejemplo de cómo se verá tu reporte.")
    print("Para generar un reporte real, ejecuta:")
    print("  python network_scanner.py <TARGET>")
    print("")
    print("="*60)


if __name__ == "__main__":
    main()
