import sqlite3

def init_db():
    # Σύνδεση (ή δημιουργία) της βάσης δεδομένων
    conn = sqlite3.connect("incidents.db")
    cursor = conn.cursor()
    
    # Δημιουργία πίνακα για την καταγραφή περιστατικών
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip_address TEXT NOT NULL,
            attack_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("[+] Η βάση δεδομένων incidents.db δημιουργήθηκε με επιτυχία!")

if __name__ == "__main__":
    init_db()