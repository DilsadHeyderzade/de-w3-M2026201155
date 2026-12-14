
import duckdb

con = duckdb.connect("week3.duckdb")

query = """
SELECT
    d.year,
    d.month,
    f.branch,
    COUNT(*) AS event_count,
    SUM(f.revenue) AS total_revenue
FROM fact_events f
JOIN dim_date d
    ON f.date_key = d.date_key
GROUP BY
    d.year,
    d.month,
    f.branch
ORDER BY
    d.year,
    d.month,
    f.branch
"""

print("INDEX-DƏN ƏVVƏL:")
before = con.execute("EXPLAIN ANALYZE " + query).fetchall()

for row in before:
    print(row[1])

print("\nINDEX YARADILIR...")
con.execute("""
    CREATE INDEX IF NOT EXISTS idx_fact_date_key
    ON fact_events(date_key)
""")

print("\nINDEX-DƏN SONRA:")
after = con.execute("EXPLAIN ANALYZE " + query).fetchall()

for row in after:
    print(row[1])

con.close()
