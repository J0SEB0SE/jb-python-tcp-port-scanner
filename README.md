# jb-python-tcp-port-scanner

A Python-based TCP Port Scanner developed using Python's built-in Socket library. This tool helps identify open TCP ports on a target IP address or domain name.

## 🚀 Features

- **Target Resolution:** Accepts IP addresses and domain names.
- **Single Port Scanning:** Scans a specific TCP port.
- **Port Range Scanning:** Scans a custom range of TCP ports.
- **Port Status Detection:** Identifies accessible and inaccessible ports.
- **Input Validation:** Handles invalid IP addresses, port numbers, and user inputs.
- **Connection Timeout:** Uses socket timeout to avoid waiting indefinitely.

## 🛠️ Technologies Used

- Python 3
- Socket Programming
- TCP/IP Networking

## 📂 Project Structure

```text
jb-python-tcp-port-scanner/
│
├── port_scanner.py
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/JOSEBOSE/jb-python-tcp-port-scanner.git
```

**2. Navigate to the project directory**

```bash
cd jb-python-tcp-port-scanner
```

**3. Run the program**

```bash
python3 port_scanner.py
```

## 💻 Usage

After running the program, enter the target IP address or domain name.

Choose one of the following scanning options:

| Option | Description |
|---|---|
| `s` | Scan a single TCP port |
| `l` | Scan a range of TCP ports |

### Example

```text
Enter the target IP or domain name:
=> 127.0.0.1

Select scanning option:
(s) Single port scan
(l) Port range scan

=> s

Enter the port number:
=> 80

Starting scan...

[OPEN] Port 80 is open on 127.0.0.1
```

## 📦 Requirements

This project uses Python's built-in `socket` library.

No external Python packages are required.

## 🎯 Learning Objectives

This project demonstrates practical knowledge of:

- Python Socket Programming
- TCP Connections
- IP Address Resolution
- Port Scanning Fundamentals
- Basic Network Reconnaissance

## ⚠️ Disclaimer

This tool is developed for educational purposes and authorized network security testing only.

Only scan systems and networks for which you have explicit permission.

## 👨‍💻 Author

**Jose Bose**

Cybersecurity Student | Python | Network Security

GitHub: [JOSEBOSE](https://github.com/JOSEBOSE)
