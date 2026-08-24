import re
import sqlite3

# Δείγματα εγγραφών log με προσομοίωση επιθέσεων
sample_logs = [
    '192.168.1.50 - - [24/Aug/2026:10:00:01] "GET /index.html HTTP/1.1" 200',
    '10.0.0.15 - - [24/Aug/2026:10:01:15] "GET /login?user=admin\' OR \'1\'=\'1 HTTP/1.1" 401',
    '192.168.1.100 - - [24/Aug/2026:10:02:30] "POST /login HTTP/1.1" 401 - Failed login',
    '172.16.0.4 - - [24/Aug/2026:10:03:00] "GET /search?q=<script>alert(1)</script> HTTP/1.1" 400',
]

def create_sample_log():
    with open("server.log", "w", encoding="utf-8") as f:
        for line in sample_logs:
            f.write(line + "\n")

def parse_logs():
    create_sample_log()
    
    # Μοτίβα επιθέσεων με χρήση Regular Expressions (Regex)
    patterns = {
        "SQL Injection Attack": (r"('|\"|%27|%22).*(OR|SELECT|UNION|DROP)", "HIGH"),
        "XSS Attack": (r"<script>|%3Cscript%3E", "MEDIUM"),
        "Failed Login Attempt": (r"Failed login", "LOW")
    }
    
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()
    incidents_found = 0

    with open("server.log", "r", encoding="utf-8") as f:
        for line in f:
            ip = line.split()[0]
            for attack_type, (pattern, severity) in patterns.items():
                if re.search(pattern, line, re.IGNORECASE):
                    cursor.execute('''
                        INSERT INTO incidents (ip_address, attack_type, severity)
                        VALUES (?, ?, ?)
                    ''', (ip, attack_type, severity))
                    incidents_found += 1
                    print(f"[!] Ανιχνεύθηκε {attack_type} από IP: {ip} [Severity: {severity}]")

    conn.commit()
    conn.close()
    print(f"\n[+] Ολοκληρώθηκε η ανάλυση! Καταγράφηκαν {incidents_found} περιστατικά στη βάση.")

if __name__ == "__main__":
    parse_logs()