
WITH monthly_item_sales AS (
    SELECT
        d.year,
        d.month,
        i.item_id,
        i.title,
        SUM(f.quantity) AS total_quantity,
        SUM(f.revenue) AS total_revenue
    FROM fact_events f
    JOIN dim_date d
        ON f.date_key = d.date_key
    JOIN dim_item i
        ON f.item_key = i.item_key
    GROUP BY
        d.year,
        d.month,
        i.item_id,
        i.title
),
ranked_items AS (
    SELECT
        *,
        RANK() OVER (
            PARTITION BY year, month
            ORDER BY total_quantity DESC
        ) AS item_rank
    FROM monthly_item_sales
)
SELECT
    year,
    month,
    item_id,
    title,
    total_quantity,
    ROUND(total_revenue, 2) AS total_revenue,
    item_rank
FROM ranked_items
WHERE item_rank <= 3
ORDER BY year, month, item_rank;
