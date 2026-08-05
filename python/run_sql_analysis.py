import os
import glob
import sqlite3
import pandas as pd

def execute_sql_analysis(db_path: str, sql_dir: str, output_dir: str):
    """
    Executes all .sql files in sql_dir against SQLite database db_path and exports CSV results to output_dir.
    """
    print(f"Connecting to database: {db_path}")
    conn = sqlite3.connect(db_path)
    os.makedirs(output_dir, exist_ok=True)

    sql_files = sorted(glob.glob(os.path.join(sql_dir, "*.sql")))
    print(f"Found {len(sql_files)} SQL query files.")

    for sql_file in sql_files:
        filename = os.path.basename(sql_file)
        query_name = os.path.splitext(filename)[0]
        print(f"\n==================================================")
        print(f"Executing: {filename}")
        print(f"==================================================")

        with open(sql_file, 'r', encoding='utf-8') as f:
            query = f.read()

        df_res = pd.read_sql_query(query, conn)
        out_csv = os.path.join(output_dir, f"{query_name}.csv")
        df_res.to_csv(out_csv, index=False)
        print(f"Results saved to: {out_csv} ({len(df_res)} rows)")
        print(df_res.head(5).to_string(index=False))

    conn.close()
    print("\nAll SQL business queries executed successfully!")

if __name__ == "__main__":
    execute_sql_analysis(
        db_path="data/cleaned/superstore.db",
        sql_dir="sql",
        output_dir="reports/sql_results"
    )
