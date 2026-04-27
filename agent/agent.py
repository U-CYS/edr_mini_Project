import threading
from process_monitor import monitor_processes
from network_monitor import monitor_network
from sender import send_log

if __name__ == "__main__":
    t1 = threading.Thread(target=monitor_processes, args=(send_log,))
    t2 = threading.Thread(target=monitor_network, args=(send_log,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()