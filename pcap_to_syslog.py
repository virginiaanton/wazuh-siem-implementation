from datetime import datetime

INPUT  = "/home/virginiaanton/siem-lab/wannacry.log"
OUTPUT = "/home/virginiaanton/siem-lab/wannacry-syslog.log"

with open(INPUT) as f, open(OUTPUT, "w") as out:
    f.readline()  # salta cabecera
    for line in f:
        fields = line.strip().split("|")
        if len(fields) < 8:
            continue
        src_ip   = fields[1] if fields[1] else "0.0.0.0"
        dst_ip   = fields[2] if fields[2] else "0.0.0.0"
        src_port = fields[4] if fields[4] else "0"
        dst_port = fields[5] if fields[5] else "0"
        length   = fields[6] if fields[6] else "0"
        info     = fields[7].strip() if fields[7] else "unknown"
        timestamp = datetime.now().strftime("%b %d %H:%M:%S")

        syslog_line = (
            f"{timestamp} wannacry-pcap tshark: "
            f"src={src_ip} dst={dst_ip} "
            f"sport={src_port} dport={dst_port} "
            f"len={length} info=\"{info}\"\n"
        )
        out.write(syslog_line)

print(f"[OK] Log generado en {OUTPUT}")
