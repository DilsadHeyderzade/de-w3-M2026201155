
-- INDEX yaradılmadan əvvəl
EXPLAIN ANALYZE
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
    f.branch;

-- INDEX yaradılır
CREATE INDEX idx_fact_date_key
ON fact_events(date_key);

-- INDEX yaradıldıqdan sonra
EXPLAIN ANALYZE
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
    f.branch;
