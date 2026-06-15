# PyScanner

A fast, multithreaded TCP port scanner written in Python. Discovers open ports, identifies running services, and grabs banners to fingerprint software versions — all from the command line.

Built as part of a cybersecurity learning project.

---

## Features

- Multithreaded scanning — scans hundreds of ports simultaneously
- Service detection — identifies services by port number (HTTP, SSH, FTP, etc.)
- Banner grabbing — fingerprints software name and version on open ports
- JSON output — save results to a structured report file
- Clean CLI — flexible arguments for any scan range

---

## Requirements

- Python 3.6+
- No external libraries — uses Python's standard library only

---

## Installation

```bash
git clone https://github.com/yourusername/pyscanner.git
cd pyscanner
```

That's it. No pip install needed.

---

## Usage

```bash
# Basic scan (ports 1-1024)
python port_scanner.py <host>

# Custom port range
python port_scanner.py <host> -s 1 -e 9999

# Adjust thread count
python port_scanner.py <host> -t 200

# Save results to JSON
python port_scanner.py <host> -o results.json

# Full example
python port_scanner.py 127.0.0.1 -s 1 -e 9999 -t 100 -o results.json
```

### Arguments

| Argument | Description | Default |
|---|---|---|
| `host` | Target IP or domain | required |
| `-s`, `--start` | Start port | 1 |
| `-e`, `--end` | End port | 1024 |
| `-t`, `--threads` | Number of threads | 100 |
| `-o`, `--output` | Save results to JSON file | none |

---

## Example Output

```
[*] Starting scan on 127.0.0.1 (127.0.0.1)
[*] Ports: 1-9999 | Threads: 100

  [+] 22/tcp    open    ssh  | SSH-2.0-OpenSSH_10.2
  [+] 631/tcp   open    ipp  | HTTP/1.0 400 Bad Request
  [+] 1716/tcp  open    xmsg
  [+] 5355/tcp  open    llmnr

[*] Scan complete in 7s — 4 open port(s) found
[*] Results saved to results.json
```

### JSON Report

```json
{
  "host": "127.0.0.1",
  "ip": "127.0.0.1",
  "scanned": "1-9999",
  "open_ports": [
    { "port": 22, "service": "ssh", "banner": "SSH-2.0-OpenSSH_10.2" },
    { "port": 631, "service": "ipp", "banner": "HTTP/1.0 400 Bad Request" },
    { "port": 1716, "service": "xmsg", "banner": null },
    { "port": 5355, "service": "llmnr", "banner": null }
  ],
  "timestamp": "2026-06-15 10:06:50"
}
```

---

## How It Works

1. Resolves the target hostname to an IP address
2. Spawns threads to scan ports concurrently (TCP connect scan)
3. For each open port, attempts banner grabbing:
   - First listens passively (catches SSH, FTP, SMTP banners)
   - If nothing received, sends an HTTP probe (catches web servers)
4. Collects and sorts results, optionally saves to JSON

---

## Legal Disclaimer

This tool is intended for use on systems you own or have **explicit written permission** to scan. Unauthorized port scanning may be illegal in your jurisdiction. The author is not responsible for any misuse of this tool.

Only use this on:
- Your own machines (`127.0.0.1`, your local network)
- Intentional practice targets like `scanme.nmap.org`
- Systems where you have written authorization

---

## Author

**Narimene** — cybersecurity student  
GitHub: [github.com/narimene-cyber](https://github.com/narimene-cyber)