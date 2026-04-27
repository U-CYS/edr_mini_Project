import psutil
import time

SUSPICIOUS_NAMES = ["nc.exe", "netcat", "powershell"]

def monitor_processes(send_log):
    seen = set()

    while True:
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                if proc.pid not in seen:
                    seen.add(proc.pid)

                    name = proc.info['name']
                    cmd = " ".join(proc.info['cmdline'] or [])

                    log = {
                        "type": "process",
                        "name": name,
                        "cmd": cmd
                    }

                    # Detection
                    if any(s in name.lower() for s in SUSPICIOUS_NAMES):
                        log["alert"] = True
                        log["severity"] = "high"

                    send_log(log)

            except:
                pass

        time.sleep(3)