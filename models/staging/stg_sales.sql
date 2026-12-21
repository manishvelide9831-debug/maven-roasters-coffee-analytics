select transaction_id, transaction_date, store_id, product_id, transaction_qty, unit_price, transaction_qty * unit_price as revenue
from silver_sales
where transaction_id is not null