
WITH scd2_revenue AS (
    SELECT
        p.branch,
        SUM(f.revenue) AS scd2_revenue
    FROM fact_events f
    JOIN dim_person p
        ON f.person_key = p.person_key
    GROUP BY p.branch
),
scd1_revenue AS (
    SELECT
        current_person.branch,
        SUM(f.revenue) AS scd1_revenue
    FROM fact_events f
    JOIN dim_person historical_person
        ON f.person_key = historical_person.person_key
    JOIN dim_person current_person
        ON historical_person.person_id = current_person.person_id
       AND current_person.is_current = TRUE
    GROUP BY current_person.branch
)
SELECT
    COALESCE(s2.branch, s1.branch) AS branch,
    ROUND(COALESCE(s2.scd2_revenue, 0), 2) AS scd2_revenue,
    ROUND(COALESCE(s1.scd1_revenue, 0), 2) AS scd1_revenue,
    ROUND(
        COALESCE(s2.scd2_revenue, 0)
        - COALESCE(s1.scd1_revenue, 0),
        2
    ) AS revenue_difference
FROM scd2_revenue s2
FULL OUTER JOIN scd1_revenue s1
    ON s2.branch = s1.branch
ORDER BY branch;
