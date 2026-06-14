import threading
import socket
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
    datefmt="%H:%M:%S"
    )

open_ports = []
common_ports = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    853: "DNS_over_TLS",
    2053: "3X-UI",
    3306: "MySQL",
    8080: "HTTP-alt"
}
lock = threading.Lock()

def check_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scan:
        scan.settimeout(1)
        result = scan.connect_ex((host, port))

    if result == 0:
        service = common_ports.get(port, "Неизвестный ресурс")
        with lock:
            open_ports.append(port)
        logging.info(f"Открытый порт {port} -- {service}")

threads = []
host = "213.176.94.35"

for port in range(20, 3000):
    flow = threading.Thread(target=check_port, args=(host, port))
    threads.append(flow)
    flow.start()

for flow in threads:
    flow.join()

