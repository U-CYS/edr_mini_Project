import psutil
import time

SUSPICIOUS_PORTS = [4444, 1337]

def monitor_network(send_log):
    while True:
        connections = psutil.net_connections(kind='inet')

        for conn in connections:
            if conn.raddr:
                log = {
                    "type": "network",
                    "ip": conn.raddr.ip,
                    "port": conn.raddr.port
                }

                if conn.raddr.port in SUSPICIOUS_PORTS:
                    log["alert"] = True
                    log["severity"] = "high"

                send_log(log)

        time.sleep(5)