# SIEM con Wazuh - Deteccion de WannaCry

Implementacion de un SIEM basado en Wazuh single-node en Docker con ingesta
de trafico real de WannaCry mediante conversion de PCAP a syslog con tshark.

## Estructura
- `docker-compose.yml` - Despliegue de Wazuh single-node
- `pcap_to_syslog.py` - Conversion de PCAP a formato syslog
- `local_decoder.xml` - Decoder personalizado para tshark
- `local_rules.xml` - Reglas de deteccion de WannaCry/EternalBlue
- `ossec.conf` - Configuracion del manager con localfile

## Requisitos
- Docker Desktop con WSL2
- tshark: `sudo apt install tshark`
- Python 3

## Uso
1. `docker compose up -d`
2. Descargar PCAP de malware-traffic-analysis.net
3. `python3 pcap_to_syslog.py`
4. `docker cp wannacry-syslog.log wazuh-manager:/var/log/`
