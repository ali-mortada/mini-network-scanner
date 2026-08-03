import socket
import threading
from queue import Queue
from datetime import datetime


VERSION = "1.0"

print(f"""
================================
     Mini Network Scanner v{VERSION}
================================
""")


target = input("Enter target IP: ")

start_port = int(input("Start port: "))
end_port = int(input("End port: "))


services = {
    20: "FTP-DATA",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP"
}


queue = Queue()
results = []


def grab_banner(s):

    try:
        request = f"GET / HTTP/1.1\r\nHost: {target}\r\n\r\n"

        s.send(request.encode())

        response = s.recv(4096).decode(errors="ignore")

        for line in response.split("\n"):
            if "Server:" in line:
                return line.strip()

    except:
        return None



def scan_port():

    while not queue.empty():

        port = queue.get()

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        try:

            result = s.connect_ex((target, port))

            if result == 0:

                service = services.get(port, "Unknown")

                banner = grab_banner(s)

                data = {
                    "port": port,
                    "service": service,
                    "banner": banner
                }

                results.append(data)

                print(f"[+] Port {port} OPEN | {service}")

                if banner:
                    print(f"    {banner}")


        except:
            pass


        finally:
            s.close()
            queue.task_done()



for port in range(start_port, end_port + 1):
    queue.put(port)



threads = []

for i in range(50):

    t = threading.Thread(target=scan_port)
    t.start()
    threads.append(t)



queue.join()



print("""
================================
          Scan Finished
================================
""")


filename = "scan_results.txt"


with open(filename, "w") as file:

    file.write("Mini Network Scanner Report\n")
    file.write("===========================\n")
    file.write(f"Target: {target}\n")
    file.write(f"Date: {datetime.now()}\n\n")


    for item in sorted(results, key=lambda x: x["port"]):

        file.write(
            f"Port: {item['port']}\n"
            f"Service: {item['service']}\n"
            f"Banner: {item['banner']}\n"
            f"----------------------\n"
        )



print(f"Results saved to {filename}")


if results:

    print("\nOpen Ports:")

    for item in sorted(results, key=lambda x: x["port"]):

        print(
            f"{item['port']} - {item['service']}"
        )

else:

    print("No open ports found")