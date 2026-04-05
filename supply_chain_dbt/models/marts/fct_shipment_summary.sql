WITH base AS (
    SELECT * FROM {{ ref('stg_shipments') }}
)

SELECT
    location,
    date,
    COUNT(shipment_id)                          AS total_shipments,
    COUNT(DISTINCT shipment_id)                 AS unique_shipments,
    SUM(CASE WHEN status = 'DELIVERED' THEN 1 ELSE 0 END) AS delivered_count,
    SUM(CASE WHEN is_delayed = TRUE THEN 1 ELSE 0 END)    AS delayed_count,
    ROUND(SUM(weight_kg), 2)                    AS total_weight_kg,
    ROUND(SUM(CASE WHEN status = 'DELIVERED' THEN 1 ELSE 0 END) 
        / COUNT(shipment_id) * 100, 1)          AS delivery_rate_pct
FROM base
GROUP BY location, date