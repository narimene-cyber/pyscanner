import socket
import threading
import argparse
import json
from datetime import datetime

results = []
lock = threading.Lock()


def scan_port(host, port, timeout=3):
    try:
        # AF_INET->ipv4 / SOCK_STREAM->TCP
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.error:
        return False


def get_service(port):
    try:
        return socket.getservbyport(port)
    except OSError:
        return "unknown"


def grab_banner(host, port, timeout=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))

        try:
            banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
            if banner:
                sock.close()
                return banner.splitlines()[0]
        except socket.timeout:
            pass

        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        return banner.splitlines()[0] if banner else None

    except (socket.error, OSError, UnicodeDecodeError):
        return None


def resolve_host(host):
    try:
        ip = socket.gethostbyname(host)
        return ip
    except socket.gaierror:
        print(f"[!] could not resolve host: {host}")
        exit(1)


def scan_worker(host, port):
    if scan_port(host, port):
        service = get_service(port)
        banner = grab_banner(host, port)
        with lock:
            results.append(
                {"port": port, "service": service, "banner": banner})
            banner_str = f" | {banner}" if banner else ""
            print(f"  [+] {port}/tcp\topen\t{service}{banner_str}")


def main():
    parser = argparse.ArgumentParser(description="Simple TCP port scanner")
    parser.add_argument("host", help="Target host (IP or domain)")
    parser.add_argument("-s", "--start", type=int, default=1,
                        help="Start port (default: 1)")
    parser.add_argument("-e", "--end", type=int, default=1024,
                        help="End port (default: 1024)")
    parser.add_argument("-t", "--threads", type=int,
                        default=100, help="Number of threads (default: 100)")
    parser.add_argument("-o", "--output", help="Save results to JSON file")
    args = parser.parse_args()

    ip = resolve_host(args.host)
    start_time = datetime.now()

    print(f"[*] Starting scan on {args.host} ({ip})")
    print(f"[*] Ports: {args.start}-{args.end} | Threads: {args.threads}\n")

    threads = []
    for port in range(args.start, args.end + 1):
        t = threading.Thread(target=scan_worker, args=(ip, port))
        threads.append(t)
        t.start()
        # keep thread count under limit
        if len(threads) >= args.threads:
            for t in threads:
                t.join()
            threads = []

    for t in threads:
        t.join()

    duration = datetime.now() - start_time
    results.sort(key=lambda x: x["port"])

    print(
        f"\n[*] Scan complete in {duration.seconds}s — {len(results)} open port(s) found")

    if args.output:
        report = {
            "host": args.host,
            "ip": ip,
            "scanned": f"{args.start}-{args.end}",
            "open_ports": results,
            "timestamp": str(datetime.now())
        }
        with open(args.output, "w") as f:
            json.dump(report, f, indent=2)
        print(f"[*] Results saved to {args.output}")


if __name__ == "__main__":
    main()
