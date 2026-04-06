select
    shipment_id,
    location,
    status,
    date,
    is_delayed,
    weight_kg,
    ingested_at
from de000_workflow_dbw.silver.shipments