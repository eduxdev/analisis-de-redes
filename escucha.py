from scapy.all import sniff, IP, TCP, UDP, get_if_addr, conf
import pandas as pd
from datetime import datetime
import socket
import sys
import os

DIA = 1
META_REGISTROS = 100000
GUARDADO_INCREMENTAL = 5000
archivo_salida = f"captura_red_dia{DIA}.csv"
lista_paquetes = []

def obtener_ip_local():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip_local = s.getsockname()[0]
        s.close()
        return ip_local
    except:
        try:
            return get_if_addr(conf.iface)
        except:
            return "192.168.1.1"

def obtener_nombre_equipo():
    try:
        return socket.gethostname()
    except:
        return "PC-Desconocido"

def identificar_servicio(puerto):
    servicios = {
        20: 'FTP-Data', 21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP',
        53: 'DNS', 67: 'DHCP', 68: 'DHCP', 69: 'TFTP', 80: 'HTTP',
        110: 'POP3', 119: 'NNTP', 123: 'NTP', 135: 'RPC', 139: 'NetBIOS',
        143: 'IMAP', 161: 'SNMP', 162: 'SNMP-Trap', 389: 'LDAP', 443: 'HTTPS',
        445: 'SMB', 465: 'SMTPS', 514: 'Syslog', 587: 'SMTP-Submission',
        636: 'LDAPS', 993: 'IMAPS', 995: 'POP3S', 1433: 'MS-SQL', 1521: 'Oracle',
        3306: 'MySQL', 3389: 'RDP', 5432: 'PostgreSQL', 5900: 'VNC',
        6379: 'Redis', 8080: 'HTTP-Alt', 8443: 'HTTPS-Alt', 9090: 'WebSocket',
        27017: 'MongoDB'
    }
    return servicios.get(puerto, 'Desconocido')

IP_LOCAL = obtener_ip_local()
NOMBRE_EQUIPO = obtener_nombre_equipo()
print(f"[+] IP Local detectada: {IP_LOCAL}")
print(f"[+] Nombre del equipo: {NOMBRE_EQUIPO}")

def identificar_equipo(ip_origen, ip_destino):
    if ip_origen == IP_LOCAL:
        return "Local"
    elif ip_destino == IP_LOCAL:
        return "Remoto"
    else:
        return "Otro"

def guardar_incrementalmente():
    global lista_paquetes
    if lista_paquetes:
        df_nuevo = pd.DataFrame(lista_paquetes)
        if os.path.exists(archivo_salida):
            df_nuevo.to_csv(archivo_salida, mode='a', header=False, index=False, encoding='utf-8')
        else:
            df_nuevo.to_csv(archivo_salida, index=False, encoding='utf-8')
        
        print(f"\n[✓] {len(lista_paquetes)} registros guardados. Total acumulado: {contar_registros()}")
        lista_paquetes = []

def contar_registros():
    if os.path.exists(archivo_salida):
        with open(archivo_salida, 'r', encoding='utf-8') as f:
            return sum(1 for _ in f) - 1
    return 0

def procesar_y_almacenar(pkt):
    if pkt.haslayer(IP):
        try:
            ip_src = pkt[IP].src
            ip_dst = pkt[IP].dst
            puerto_origen = pkt.sport if pkt.haslayer(TCP) or pkt.haslayer(UDP) else 0
            puerto_destino = pkt.dport if pkt.haslayer(TCP) or pkt.haslayer(UDP) else 0
            timestamp_actual = datetime.now()
            
            datos = {
                "Fecha": timestamp_actual.strftime("%Y-%m-%d"),
                "Hora": timestamp_actual.strftime("%H:%M:%S.%f")[:-3],
                "Timestamp": timestamp_actual.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3],
                "IP Origen": ip_src,
                "IP Destino": ip_dst,
                "Puerto Origen": puerto_origen,
                "Puerto Destino": puerto_destino,
                "Protocolo": "TCP" if pkt.haslayer(TCP) else "UDP" if pkt.haslayer(UDP) else "Otro",
                "Longitud": len(pkt),
                "Tipo Servicio": identificar_servicio(puerto_destino),
                "Nombre Equipo": NOMBRE_EQUIPO,
                "Equipo Local": identificar_equipo(ip_src, ip_dst)
            }
            lista_paquetes.append(datos)
            
            if len(lista_paquetes) % 100 == 0:
                total = contar_registros() + len(lista_paquetes)
                print(f">> Capturados: {total} / {META_REGISTROS} ({(total/META_REGISTROS)*100:.1f}%)", end='\r')
            
            if len(lista_paquetes) >= GUARDADO_INCREMENTAL:
                guardar_incrementalmente()
                
        except Exception as e:
            pass

print(f"\n{'='*60}")
print(f"  CAPTURA DE TRÁFICO DE RED - DÍA {DIA}")
print(f"{'='*60}")
print(f"Meta: {META_REGISTROS:,} paquetes")
print(f"Guardado incremental cada: {GUARDADO_INCREMENTAL:,} paquetes")
print(f"Archivo de salida: {archivo_salida}")
print(f"Presiona Ctrl+C para finalizar la captura")
print(f"{'='*60}\n")

try:
    sniff(prn=procesar_y_almacenar, count=META_REGISTROS, store=0)
    print("\n[✓] Meta de captura alcanzada!")
except KeyboardInterrupt:
    print("\n\n[!] Captura detenida manualmente.")

guardar_incrementalmente()

total_final = contar_registros()
print(f"\n{'='*60}")
print(f"  RESUMEN DE CAPTURA")
print(f"{'='*60}")
print(f"Total de registros: {total_final:,}")
print(f"Archivo guardado: {archivo_salida}")
print(f"IP Local: {IP_LOCAL}")
print(f"Nombre Equipo: {NOMBRE_EQUIPO}")
print(f"{'='*60}\n")