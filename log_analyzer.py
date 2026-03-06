failed_logins = {}

with open("sample_logs.txt", "r") as file:
    for line in file:
        if "LOGIN_FAILED" in line:
            parts = line.split("ip=")
            ip = parts[1].strip()

            if ip in failed_logins:
                failed_logins[ip] += 1
            else:
                failed_logins[ip] = 1

print("\nSuspicious Activity Report\n")

for ip, count in failed_logins.items():
    if count >= 3:
        print(f"ALERT: Possible brute-force attack from IP {ip} ({count} failed attempts)")
    else:
        print(f"Warning: Failed login attempts from IP {ip} ({count} attempts)")