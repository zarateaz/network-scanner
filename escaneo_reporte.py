import os
import subprocess

def run_nmap():
    target = input("Introduce la IP o dominio a escanear: ")
    output_name = "reporte_nmap"
    
    print(f"\n[+] Iniciando escaneo completo sobre {target}...")
    
    # Comando Nmap: Versiones, Scripts, SO, todos los puertos y salida en todos los formatos
    command = f"sudo nmap -sV -sC -O -p- -T4 --script vuln {target} -oA {output_name}"
    
    try:
        subprocess.run(command, shell=True, check=True)
        print(f"\n[+] Escaneo finalizado. Archivos generados: {output_name}.xml, .nmap, .gnmap")
        
        # Intentar convertir a HTML si xsltproc está instalado
        print("[+] Convirtiendo reporte a HTML...")
        os.system(f"xsltproc {output_name}.xml -o reporte_final.html")
        print("[+] ¡Reporte HTML generado con éxito!")
        
    except Exception as e:
        print(f"[-] Error: {e}")

if __name__ == "__main__":
    run_nmap()
