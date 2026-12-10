# Write your MySQL query statement below
select 
    round(100* sum(Min(order_date) = Min(customer_pref_delivery_date)) over()/count(*) over(),2) as immediate_percentage
from delivery
group by customer_id 
limit 1;