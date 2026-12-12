log_data = """2026-12-12 10:01 FAILED login user=admin ip=192.168.1.5
2026-12-12 10:02 SUCCESS login user=tanisha ip=10.0.0.2
2026-12-12 10:03 FAILED login user=root ip=192.168.1.5
2026-12-12 10:04 FAILED login user=guest ip=172.16.0.9
2026-12-12 10:05 FAILED login user=admin ip=192.168.1.5"""

with open("/tmp/server.log", "w") as file:
    file.write(log_data)

counts = {}

with open("/tmp/server.log", "r") as file:
    for line in file:
        if "FAILED" in line:
            parts = line.split()
            ip_part = parts[-1]
            ip = ip_part.replace("ip=", "")
            if ip in counts:
                counts[ip] = counts[ip] + 1
            else:
                counts[ip] = 1

for ip in counts:
    print(ip, "->", counts[ip])
    if counts[ip] >= 3:
        print("SUSPICIOUS:", ip)
