import sqlite3

def generate_report():
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()

    print("\n==========================================")
    print("      SECURITY INCIDENT REPORT           ")
    print("==========================================")

    # 1. Συνολικός αριθμός περιστατικών
    cursor.execute("SELECT COUNT(*) FROM incidents")
    total = cursor.fetchone()[0]
    print(f"Συνολικά Καταγεγραμμένα Συμβάντα: {total}\n")

    # 2. Κατανομή ανά επίπεδο κινδύνου (Severity)
    print("--- Κατανομή ανά Επίπεδο Κινδύνου ---")
    cursor.execute("SELECT severity, COUNT(*) FROM incidents GROUP BY severity")
    for severity, count in cursor.fetchall():
        print(f"• [{severity}]: {count}")

    # 3. Κατανομή ανά τύπο επίθεσης
    print("\n--- Τύποι Επιθέσεων ---")
    cursor.execute("SELECT attack_type, COUNT(*) FROM incidents GROUP BY attack_type")
    for attack_type, count in cursor.fetchall():
        print(f"• {attack_type}: {count}")

    # 4. Λίστα ύποπτων διευθύνσεων IP
    print("\n--- Ύποπτες Διευθύνσεις IP ---")
    cursor.execute("SELECT DISTINCT ip_address FROM incidents")
    for ip in cursor.fetchall():
        print(f"• IP: {ip[0]}")

    print("==========================================\n")
    conn.close()

if __name__ == "__main__":
    generate_report()