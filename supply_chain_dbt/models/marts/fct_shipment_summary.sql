with base as (
    select * from {{ ref('stg_shipments') }}
)

select
    location,
    date,
    count(shipment_id) as total_shipments,
    count(distinct shipment_id) as unique_shipments,
    sum(case when status = 'DELIVERED' then 1 else 0 end) as delivered_count,
    sum(case when is_delayed = true then 1 else 0 end) as delayed_count,
    round(sum(weight_kg), 2) as total_weight_kg,
    round(
        sum(case when status = 'DELIVERED' then 1 else 0 end) * 100.0
        / count(shipment_id),
        1
    ) as delivery_rate_pct
from base
group by location, date