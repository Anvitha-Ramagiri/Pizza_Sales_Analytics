Use pizza_db; 

#1.Total Revenue
Select Round(Sum(total_price),2) as Total_Revenue
From pizza_sales; 

#2.Total Orders
Select Count(distinct order_id) as Total_Orders
From pizza_sales; 

#3.Total Pizzas Sold
Select Sum(quantity) as Total_Pizzas_sold
From pizza_sales; 

#4.Average Order Value
Select Round(Sum(total_price)/Count(distinct order_id),2) as Average_Order_Value
From pizza_sales; 

#5.Average Pizza Price
Select Round(Avg(unit_price),2) as Average_Pizza_Price
From pizza_sales; 

#6.Highest Order Value
Select Max(total_price) as Highest_Order
From pizza_sales; 

#7.Lowest Order Value
Select Min(total_price) as Highest_Order
From pizza_sales; 

#8.Revenue by Category
Select pizza_category,Round(Sum(total_price),2) as Revenue
From pizza_sales
Group by pizza_category
Order by Revenue Desc; 

#9.Quantity by Category
Select pizza_category,Sum(quantity) as Quantity_sold
From pizza_sales
group by pizza_category
Order by Quantity_Sold Desc; 

#10.Revenue by Pizza Size
Select pizza_size,Round(Sum(total_price),2) as Revenue
From pizza_sales
Group by pizza_size
Order by Revenue Desc; 

#11.Quantity by Pizza Size
Select pizza_size,Sum(quantity) as Quantity_Sold
From pizza_sales
Group by pizza_size
Order by Quantity_Sold Desc; 

#12.Top 10 Best Selling Pizzas
Select pizza_name,Sum(quantity) as Quantity_Sold
From pizza_sales
group by pizza_name
Order by Quantity_Sold Desc
Limit 10; 

#13.Bottom 10 Selling Pizzas
Select pizza_name,Sum(quantity) as Quantity_sold
From pizza_sales
group by pizza_name
Order by Quantity_sold
Limit 10; 

#14.Top Revenue Pizzas
Select pizza_name,Round(Sum(total_price),2) as Revenue
From pizza_sales
group by pizza_name
order by Revenue Desc
limit 10; 

#15.Monthly Revenue
Select Month_Name,Round(Sum(total_price),2) as Revenue
From pizza_sales
group by Month_Name
Order by Month;
 
#16.Daily Revenue 
Select Day_Name,Round(Sum(total_price),2) as Revenue
From pizza_sales
group by Day_Name; 

#17.Order by Hour
Select Hour,Count(order_id)  as Orders
From pizza_sales
group by hour
order by hour; 

#18.Revenue by Hour
Select Hour,Round(Sum(total_price),2) as Revenue
From pizza_sales
group by Hour
order by Hour; 

#19.Weekend vs Weekday Revenue
Select
Case
When Day_Name IN ('Saturday','Sunday')
Then 'Weekend'
Else 'Weekday'
End AS Sales_Type,
Round(SUM(total_price),2) AS Revenue
From pizza_sales
group by  Sales_Type; 

#20.Revenue Contribution by Category
Select pizza_category,Round(
Sum(total_price)/
(Select Sum(total_price) From pizza_sales)*100,2) as Revenue_Percentage
From pizza_sales
Group By pizza_category
Order By Revenue_Percentage DESC; 

#21.Most Expensive Pizza
Select pizza_name,Max(unit_price) as Price
From pizza_sales
group by pizza_name
order by Price Desc
Limit 5;

#22.Number of Pizza Types
Select Count(Distinct pizza_name) as Pizza_Types
From pizza_sales;

#23.Number of Categories
Select Count(Distinct pizza_category) as Categories
From pizza_sales; 

#24.Number of Pizza Sizes
Select Count(Distinct pizza_size) as Sizes
From pizza_sales; 

#25.Average Revenue by Category
Select pizza_category , Round(Avg(total_price),2) as Average_Revenue
From pizza_sales
group by pizza_category
order by Average_Revenue Desc; 

#26.Highest Revenue Day
Select order_date,Round(Sum(total_price),2) as Revenue
from pizza_sales
group by order_date
order by Revenue Desc
Limit 10; 

#27.Total Order by Date
Select order_date,Count(Distinct order_id) as Orders
from pizza_sales
group by order_date
order by order_date; 

#28.Top Revenue Category
Select pizza_category,Round(Sum(total_price),2) as Revenue
From pizza_sales
group by pizza_category
order by Revenue Desc
Limit 1; 

#29.Most Popular Pizza Size
Select pizza_size,Sum(quantity) as Quantity 
From pizza_sales
group by pizza_size
order by Quantity Desc
Limit 1; 

#30.Top 5 Busy Hours
Select Hour,Count(order_id) as Orders
From pizza_sales
group by hour
order by orders Desc
Limit 5; 

