# Mini Project: Simple Security Log Analyzer

import re

failed_login = 0
ip_count = {}

file_path = r"D:\Security-Log-Analyzer\security.log"

try:
    with open(file_path, "r") as f:
        for line in f:
            # count failed logins
            if "failed login" in line.lower():
                failed_login += 1

            # extracting IP
            ip_match = re.search(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line) 
            if ip_match:
                ip = ip_match.group()
                ip_count[ip] = ip_count.get(ip, 0) + 1

            # re.search: This function scans through the current line from left to right. It stops as soon as it finds the first thing that looks like an IP address
            # .group(): This method tells Python, "Give me the actual text string that matched the pattern"

except FileNotFoundError:
    print("File not found. Please check the path.")
    exit()

print(f"Total failed logins : {failed_login}")
print("\nIP Activity: ")

for ip, count in ip_count.items():
    print(f"{ip} -> {count}")

print("\nSuspicious IPs:")
for ip, count in ip_count.items():
    if count > 2:   
        print("Suspicious:", ip)

# writing to a file
with open("report.txt", "w") as report:  
    report.write(f"Total failed logins: {failed_login}\n\n")
    report.write("IP activity:\n")

    for ip, count in ip_count.items():
        report.write(f"{ip} -> {count}\n")

    report.write("\nSuspicious IPs:\n")
    for ip, count in ip_count.items():
        if count > 2:
            report.write(f"{ip}\n")