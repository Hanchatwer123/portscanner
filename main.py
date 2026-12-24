import datetime
import json
import socket
import sys


def check(host, port, timeout):
  with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.settimeout(timeout)
    status = s.connect_ex((host, port))
    return status == 0


def get_serv(port):
  try:
    return socket.getservbyport(port, "tcp")
  except OSError:
    return "unknown"


def save_json(report, filename="results.json"):
  try:
    with open(filename, "w", encoding="utf-8") as f:
      json.dump(report, f, indent=4, ensure_ascii=False)
    print(f"Report saved: {filename}")
  except OSError as e:
    print(f"Error saving JSON report: {e}")


def save_html(report, filename="report.html"):
  rows = ""
  for item in report["results"]:
    color = "green" if item["state"] == "OPEN" else "#888"
    rows += (
        f"<tr>"
        f"<td>{item['port']}</td>"
        f"<td style='color: {color}; font-weight: bold;'>{item['state']}</td>"
        f"<td>{item['service']}</td>"
        f"</tr>\n"
    )

  html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Network Scan Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; color: #222; }}
        table {{ border-collapse: collapse; width: 420px; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 8px 12px; text-align: left; }}
        th {{ background-color: #f4f4f4; }}
    </style>
</head>
<body>
    <h2>Network Scan Report</h2>
    <p><strong>Target:</strong> {report['target']}</p>
    <p><strong>Timestamp:</strong> {report['timestamp']}</p>
    <table>
        <tr>
            <th>PORT</th>
            <th>STATE</th>
            <th>SERVICE</th>
        </tr>
        {rows}
    </table>
</body>
</html>
"""
  try:
    with open(filename, "w", encoding="utf-8") as f:
      f.write(html)
    print(f"HTML report saved: {filename}")
  except OSError as e:
    print(f"Error saving HTML report: {e}")


def main():
  target = input("Enter host or IP: ").strip()
  if not target:
    print("Host or IP cannot be empty.")
    sys.exit()

  try:
    ip = socket.gethostbyname(target)
  except socket.gaierror:
    print(f"{target} is not found")
    sys.exit()

  try:
    startp = int(input("Enter start port: "))
    endp = int(input("Enter end port: "))
  except ValueError:
    print("Ports must be integers.")
    sys.exit()

  if not (1 <= startp <= endp <= 65535):
    print("Ports are not accepted (must be 1–65535, start <= end).")
    sys.exit()

  results = []
  print(f"\nTarget: {ip}\n")
  print(f"{'PORT':<8} {'STATE':<11} {'SERVICE'}")

  try:
    for port in range(startp, endp + 1):
      is_open = check(ip, port, 0.2)
      state = "OPEN" if is_open else "CLOSED"
      serv = get_serv(port)
      print(f"{port:<8} {state:<11} {serv}")
      results.append({"port": port, "state": state, "service": serv})
  except KeyboardInterrupt:
    print("\nScan interrupted by user. Saving partial results...")

  report = {
      "target": ip,
      "timestamp": datetime.datetime.now().isoformat(timespec="seconds"),
      "results": results,
  }

  print("\nScan completed.")
  save_json(report)
  save_html(report)


if __name__ == "__main__":
  main()
