
import duckdb
from pathlib import Path

con = duckdb.connect("week3.duckdb")

query_files = [
    "01_monthly_branch_revenue.sql",
    "02_top3_items.sql",
    "03_monthly_growth.sql",
    "04_never_used_items.sql",
    "05_scd2_vs_scd1.sql"
]

for file_name in query_files:
    print("\n" + "=" * 60)
    print(file_name)
    print("=" * 60)

    sql = Path("queries", file_name).read_text(encoding="utf-8")
    result = con.execute(sql).fetchdf()

    print(result.head(10).to_string(index=False))
    print(f"\nÜmumi sətir sayı: {len(result)}")

con.close()
