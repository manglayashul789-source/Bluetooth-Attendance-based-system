import asyncio
from bleak import BleakScanner
import sqlite3
from datetime import datetime
import pandas as pd
from openpyxl.workbook import Workbook

# Registered device (MAC → Name)
registered_device = {"34:25:7D:BB:C8:6F":"None",
"1C:39:D6:4B:FB:FF":"None",
"46:F7:36:74:FF:2C":"None",
"66:76:8A:19:1F:B4":"None",
"7F:E7:E8:19:BB:42":"None"}
# Setup SQLite database
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute('''CREATE TABLE IF NOT EXISTS attendance
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 mac TEXT NOT NULL,
                 date TEXT NOT NULL,
                 status TEXT NOT NULL)''')

# Scan and mark attendance
async def main():
    print("🔍 Scanning for devices...")
    devices = await BleakScanner.discover()
    for d in devices:
        if d.address in registered_device:
            cursor.execute("INSERT INTO attendance (name, mac, date, status) VALUES (?, ?, ?, ?)",
                           (registered_device[d.address], d.address,
                            datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "Present"))
            print(f"✅ {registered_device[d.address]} marked present.")
        else:
            print(f"❌ Unknown device: {d.name} ({d.address})")
    conn.commit()

    # Export to Excel after marking attendance
    df = pd.read_sql_query("SELECT * FROM attendance", conn)
    df.to_excel("attendance.xlsx", index=False)
    print("📊 Attendance exported to Excel successfully!")

asyncio.run(main())
conn.close()