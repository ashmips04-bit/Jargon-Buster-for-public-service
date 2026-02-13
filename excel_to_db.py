import pandas as pd
import sqlite3

EXCEL_PATH = "JB_sheet.xlsx"
DB_PATH = "jb_data.db"

df = pd.read_excel(EXCEL_PATH)

conn = sqlite3.connect(DB_PATH)

df.to_sql("jb_messages", conn, if_exists="replace", index=False)

conn.close()

print("SUCCESS: Excel converted to Database!")
