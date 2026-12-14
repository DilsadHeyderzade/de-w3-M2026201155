
WITH monthly_revenue AS (
    SELECT
        d.year,
        d.month,
        f.branch,
        SUM(f.revenue) AS total_revenue
    FROM fact_events f
    JOIN dim_date d
        ON f.date_key = d.date_key
    GROUP BY
        d.year,
        d.month,
        f.branch
),
revenue_comparison AS (
    SELECT
        year,
        month,
        branch,
        total_revenue,
        LAG(total_revenue) OVER (
            PARTITION BY branch
            ORDER BY year, month
        ) AS previous_revenue
    FROM monthly_revenue
)
SELECT
    year,
    month,
    branch,
    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(previous_revenue, 2) AS previous_revenue,
    ROUND(
        100.0 * (total_revenue - previous_revenue)
        / NULLIF(previous_revenue, 0),
        2
    ) AS growth_percentage
FROM revenue_comparison
ORDER BY year, month, branch;
