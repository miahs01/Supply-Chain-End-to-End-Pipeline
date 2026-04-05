SELECT
    shipment_id,
    location,
    status,
    date,
    is_delayed,
    weight_kg,
    ingested_at
FROM delta.`abfss://silver@de000workflowsa.dfs.core.windows.net/shipments/`