
WITH monthly_stats AS (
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
)
SELECT
    year,
    month,
    branch,
    event_count,
    ROUND(total_revenue, 2) AS total_revenue
FROM monthly_stats
ORDER BY
    year,
    month,
    branch;
