#!/usr/bin/env python3
"""
Network Scanner - Zarate AZ
Escáner de redes profesional con reportes PDF detallados
Autor: zaratepkm.3@gmail.com
"""

import nmap
import datetime
import socket
import platform
import subprocess
import json
from typing import Dict, List, Any
import argparse
import sys


class NetworkScanner:
    """Clase principal para escaneo de redes con Nmap"""
    
    def __init__(self, target: str, arguments: str = "-sV -sC -O"):
        """
        Inicializa el escáner de red
        
        Args:
            target: IP o rango de IPs a escanear (ej: 192.168.1.0/24)
            arguments: Argumentos de Nmap (por defecto: -sV -sC -O)
        """
        self.target = target
        self.arguments = arguments
        self.scanner = nmap.PortScanner()
        self.scan_results = {}
        self.scan_info = {}
        
    def validate_target(self) -> bool:
        """Valida que el target sea accesible"""
        try:
            # Intenta resolver el nombre si es un hostname
            socket.gethostbyname(self.target.split('/')[0])
            return True
        except socket.error:
            print(f"❌ Error: No se puede resolver {self.target}")
            return False
    
    def perform_scan(self) -> Dict[str, Any]:
        """
        Ejecuta el escaneo de red
        
        Returns:
            Diccionario con los resultados del escaneo
        """
        print(f"\n🔍 Iniciando escaneo de: {self.target}")
        print(f"⚙️  Argumentos: {self.arguments}")
        print("⏳ Este proceso puede tomar varios minutos...\n")
        
        try:
            # Ejecutar el escaneo
            self.scanner.scan(hosts=self.target, arguments=self.arguments)
            
            # Guardar información del escaneo
            self.scan_info = {
                'command': self.scanner.command_line(),
                'scaninfo': self.scanner.scaninfo(),
                'start_time': datetime.datetime.now(),
                'target': self.target
            }
            
            # Procesar resultados
            self.scan_results = self._process_results()
            
            print(f"✅ Escaneo completado!")
            print(f"📊 Hosts encontrados: {len(self.scan_results['hosts'])}")
            
            return self.scan_results
            
        except nmap.PortScannerError as e:
            print(f"❌ Error en Nmap: {e}")
            sys.exit(1)
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
            sys.exit(1)
    
    def _process_results(self) -> Dict[str, Any]:
        """Procesa los resultados del escaneo en un formato estructurado"""
        results = {
            'scan_info': self.scan_info,
            'hosts': [],
            'summary': {
                'total_hosts': 0,
                'hosts_up': 0,
                'hosts_down': 0,
                'total_ports': 0,
                'open_ports': 0,
                'closed_ports': 0,
                'filtered_ports': 0
            }
        }
        
        all_hosts = self.scanner.all_hosts()
        results['summary']['total_hosts'] = len(all_hosts)
        
        for host in all_hosts:
            host_data = self._extract_host_info(host)
            results['hosts'].append(host_data)
            
            # Actualizar sumario
            if host_data['state'] == 'up':
                results['summary']['hosts_up'] += 1
            else:
                results['summary']['hosts_down'] += 1
            
            # Contar puertos
            for port_info in host_data['ports']:
                results['summary']['total_ports'] += 1
                if port_info['state'] == 'open':
                    results['summary']['open_ports'] += 1
                elif port_info['state'] == 'closed':
                    results['summary']['closed_ports'] += 1
                elif port_info['state'] == 'filtered':
                    results['summary']['filtered_ports'] += 1
        
        return results
    
    def _extract_host_info(self, host: str) -> Dict[str, Any]:
        """Extrae información detallada de un host"""
        host_info = {
            'ip': host,
            'hostname': '',
            'state': '',
            'os': [],
            'ports': [],
            'mac_address': '',
            'vendor': ''
        }
        
        # Estado del host
        host_info['state'] = self.scanner[host].state()
        
        # Hostname
        if 'hostnames' in self.scanner[host]:
            hostnames = self.scanner[host]['hostnames']
            if hostnames and len(hostnames) > 0:
                host_info['hostname'] = hostnames[0].get('name', '')
        
        # Dirección MAC
        if 'addresses' in self.scanner[host]:
            addresses = self.scanner[host]['addresses']
            if 'mac' in addresses:
                host_info['mac_address'] = addresses['mac']
        
        # Vendor
        if 'vendor' in self.scanner[host]:
            vendor = self.scanner[host]['vendor']
            if vendor and host_info['mac_address'] in vendor:
                host_info['vendor'] = vendor[host_info['mac_address']]
        
        # Sistema operativo
        if 'osmatch' in self.scanner[host]:
            for os_match in self.scanner[host]['osmatch']:
                host_info['os'].append({
                    'name': os_match.get('name', ''),
                    'accuracy': os_match.get('accuracy', '0')
                })
        
        # Puertos
        if 'tcp' in self.scanner[host]:
            for port, port_data in self.scanner[host]['tcp'].items():
                port_info = {
                    'port': port,
                    'state': port_data.get('state', 'unknown'),
                    'service': port_data.get('name', 'unknown'),
                    'product': port_data.get('product', ''),
                    'version': port_data.get('version', ''),
                    'extrainfo': port_data.get('extrainfo', ''),
                    'cpe': port_data.get('cpe', ''),
                    'scripts': {}
                }
                
                # Scripts NSE
                if 'script' in port_data:
                    port_info['scripts'] = port_data['script']
                
                host_info['ports'].append(port_info)
        
        # Ordenar puertos
        host_info['ports'].sort(key=lambda x: x['port'])
        
        return host_info
    
    def save_json(self, filename: str = "scan_results.json"):
        """Guarda los resultados en formato JSON"""
        # Convertir datetime a string
        results_copy = self.scan_results.copy()
        if 'scan_info' in results_copy and 'start_time' in results_copy['scan_info']:
            results_copy['scan_info']['start_time'] = \
                results_copy['scan_info']['start_time'].isoformat()
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results_copy, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Resultados guardados en: {filename}")
    
    def print_summary(self):
        """Imprime un resumen del escaneo en consola"""
        print("\n" + "="*60)
        print("📊 RESUMEN DEL ESCANEO")
        print("="*60)
        
        summary = self.scan_results['summary']
        print(f"\n🖥️  Hosts totales: {summary['total_hosts']}")
        print(f"✅ Hosts activos: {summary['hosts_up']}")
        print(f"❌ Hosts inactivos: {summary['hosts_down']}")
        print(f"\n🔌 Total de puertos: {summary['total_ports']}")
        print(f"🟢 Puertos abiertos: {summary['open_ports']}")
        print(f"🔴 Puertos cerrados: {summary['closed_ports']}")
        print(f"🟡 Puertos filtrados: {summary['filtered_ports']}")
        
        print("\n" + "="*60)
        print("🎯 HOSTS DETECTADOS")
        print("="*60)
        
        for host in self.scan_results['hosts']:
            if host['state'] == 'up':
                print(f"\n📍 IP: {host['ip']}")
                if host['hostname']:
                    print(f"   Hostname: {host['hostname']}")
                if host['mac_address']:
                    print(f"   MAC: {host['mac_address']}")
                if host['vendor']:
                    print(f"   Fabricante: {host['vendor']}")
                
                if host['os']:
                    print(f"   OS: {host['os'][0]['name']} ({host['os'][0]['accuracy']}% confianza)")
                
                if host['ports']:
                    print(f"\n   🔌 Puertos abiertos:")
                    for port in host['ports']:
                        if port['state'] == 'open':
                            service_info = f"{port['service']}"
                            if port['product']:
                                service_info += f" ({port['product']}"
                                if port['version']:
                                    service_info += f" {port['version']}"
                                service_info += ")"
                            print(f"      • {port['port']}/tcp - {service_info}")


def main():
    """Función principal"""
    parser = argparse.ArgumentParser(
        description='🔍 Network Scanner - Escáner de redes profesional con Nmap',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  %(prog)s 192.168.1.1                    # Escaneo básico de un host
  %(prog)s 192.168.1.0/24                 # Escaneo de toda la red
  %(prog)s 192.168.1.1-50                 # Escaneo de rango
  %(prog)s 192.168.1.1 -a "-sV -sC"       # Escaneo con argumentos personalizados
  %(prog)s 192.168.1.0/24 -o mi_reporte   # Guardar con nombre personalizado

Argumentos Nmap comunes:
  -sV        Detectar versiones de servicios
  -sC        Ejecutar scripts por defecto
  -O         Detectar sistema operativo
  -A         Escaneo agresivo (OS, versión, scripts, traceroute)
  -p-        Escanear todos los puertos
  -F         Escaneo rápido (top 100 puertos)
  -T4        Velocidad de escaneo (0-5, siendo 5 el más rápido)
        """
    )
    
    parser.add_argument(
        'target',
        help='IP o rango de IPs a escanear (ej: 192.168.1.0/24)'
    )
    
    parser.add_argument(
        '-a', '--arguments',
        default='-sV -sC -O',
        help='Argumentos de Nmap (default: -sV -sC -O)'
    )
    
    parser.add_argument(
        '-o', '--output',
        default='network_scan',
        help='Nombre base para archivos de salida (default: network_scan)'
    )
    
    parser.add_argument(
        '--json-only',
        action='store_true',
        help='Generar solo archivo JSON, sin PDF'
    )
    
    args = parser.parse_args()
    
    # Banner
    print("="*60)
    print("🔍 NETWORK SCANNER - Zarate AZ")
    print("="*60)
    print(f"📧 Contacto: zaratepkm.3@gmail.com")
    print(f"🖥️  Sistema: {platform.system()} {platform.release()}")
    print(f"🐍 Python: {platform.python_version()}")
    print("="*60)
    
    # Verificar que Nmap esté instalado
    try:
        subprocess.run(['nmap', '--version'], 
                      capture_output=True, 
                      check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\n❌ ERROR: Nmap no está instalado.")
        print("📦 Instala Nmap con:")
        print("   • Ubuntu/Debian: sudo apt-get install nmap")
        print("   • macOS: brew install nmap")
        print("   • Windows: descarga desde https://nmap.org/download.html")
        sys.exit(1)
    
    # Crear escáner
    scanner = NetworkScanner(args.target, args.arguments)
    
    # Validar target
    if not scanner.validate_target():
        sys.exit(1)
    
    # Realizar escaneo
    results = scanner.perform_scan()
    
    # Guardar JSON
    json_file = f"{args.output}.json"
    scanner.save_json(json_file)
    
    # Imprimir resumen
    scanner.print_summary()
    
    # Generar PDF
    if not args.json_only:
        print(f"\n📄 Generando reporte PDF...")
        from pdf_generator import PDFReportGenerator
        
        pdf_generator = PDFReportGenerator(results)
        pdf_file = f"{args.output}.pdf"
        pdf_generator.generate_report(pdf_file)
        print(f"✅ Reporte PDF generado: {pdf_file}")
    
    print("\n✨ ¡Proceso completado exitosamente!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
