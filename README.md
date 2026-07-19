# 🍕 Pizza Sales Analytics

## 📖 Project Overview

Pizza Sales Analytics is an end-to-end Data Analytics project that analyzes pizza sales data to uncover business insights. The project demonstrates the complete analytics workflow, including data cleaning, exploratory data analysis (EDA), data visualization, SQL analysis, and an interactive Power BI dashboard.

The project is designed to showcase practical data analytics skills using Python, MySQL, and Power BI.

---

## 🎯 Objectives

- Clean and preprocess raw pizza sales data
- Perform Exploratory Data Analysis (EDA)
- Generate key business KPIs
- Create visualizations using Matplotlib
- Analyze sales data using SQL
- Build an interactive Power BI dashboard
- Identify trends and business insights

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- MySQL
- Power BI
- Excel

---

## 📂 Project Structure

```
pizza sales/
│
├── dataset/
│   └── pizza_sales.csv
│
├── python/
│   ├── data_cleaning.py
│   ├── eda.py
│   └── visualization.py
│
├── sql/
│   └── pizza_sales_queries.sql
│
├── powerbi/
│   ├── pizzasales.pbix
│   ├── dashboard_page1.png
│   └── dashboard_page2.png
│
├── images/
│   ├── category_sales.png
│   ├── category_quantity.png
│   ├── category_contribution.png
│   ├── pizza_size.png
│   ├── size_revenue.png
│   ├── monthly_revenue.png
│   ├── daily_revenue.png
│   ├── hourly_orders.png
│   ├── hourly_revenue.png
│   ├── top10_pizzas.png
│   ├── top10_revenue.png
│   ├── revenue_distribution.png
│   └── boxplot_revenue.png
│
├── cleaned_pizza_sales.csv
├── category_revenue.csv
├── daily_revenue.csv
├── hourly_revenue.csv
├── monthly_revenue.csv
├── size_revenue.csv
├── top10_pizzas.csv
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

The dataset contains pizza order transactions with the following information:

- Pizza ID
- Order ID
- Order Date
- Order Time
- Pizza Name
- Pizza Category
- Pizza Size
- Quantity
- Unit Price
- Total Price

---

## 🧹 Data Cleaning

The data cleaning process includes:

- Checking missing values
- Removing duplicate records
- Correcting data types
- Converting date and time columns
- Creating new features
  - Year
  - Month
  - Day
  - Hour
- Validating revenue calculations
- Exporting the cleaned dataset

---

## 📈 Exploratory Data Analysis (EDA)

Key metrics calculated:

- Total Revenue
- Total Orders
- Total Pizzas Sold
- Average Order Value
- Average Pizza Price
- Revenue by Category
- Revenue by Pizza Size
- Monthly Revenue
- Daily Revenue
- Revenue by Hour
- Orders by Hour
- Top 10 Best-Selling Pizzas
- Revenue Contribution by Category

---

## 📉 Visualizations

The project generates multiple charts using Matplotlib:

- Revenue by Pizza Category
- Revenue by Pizza Size
- Monthly Revenue Trend
- Daily Revenue
- Orders by Hour
- Revenue by Hour
- Top 10 Best-Selling Pizzas
- Top Revenue-Generating Pizzas
- Revenue Distribution
- Revenue Box Plot
- Revenue Contribution by Category

All charts are automatically saved in the **images** folder.

---

## 🗄️ SQL Analysis

The SQL script (`pizza_sales_queries.sql`) contains queries for:

- Total Revenue
- Total Orders
- Total Pizzas Sold
- Average Order Value
- Revenue by Category
- Revenue by Pizza Size
- Monthly Revenue
- Daily Revenue
- Hourly Revenue
- Orders by Hour
- Top 10 Best-Selling Pizzas
- Top Revenue-Generating Pizzas
- Revenue Contribution
- Business Performance Analysis

---

## 📊 Power BI Dashboard

The interactive Power BI dashboard includes:

### KPI Cards

- Total Revenue
- Total Orders
- Total Quantity Sold
- Average Order Value

### Visualizations

- Monthly Revenue Trend
- Revenue by Pizza Category
- Revenue by Pizza Size
- Top 10 Best-Selling Pizzas
- Orders by Hour
- Revenue by Hour
- Daily Revenue
- Revenue Contribution

### Filters

- Month
- Pizza Category
- Pizza Size
- Pizza Name

Dashboard screenshots are available in the **powerbi** folder.

---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/pizza-sales-analytics.git
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Data Cleaning

```bash
python python/data_cleaning.py
```

### 4. Run Exploratory Data Analysis

```bash
python python/eda.py
```

### 5. Generate Visualizations

```bash
python python/visualization.py
```

### 6. Run SQL Queries

- Open MySQL Workbench.
- Create the database and import `cleaned_pizza_sales.csv`.
- Execute:

```
sql/pizza_sales_queries.sql
```

### 7. Open Power BI

Open:

```
powerbi/pizzasales.pbix
```

Refresh the data if required.

---

## 📌 Project Highlights

- End-to-end Data Analytics project
- Python data preprocessing
- Exploratory Data Analysis (EDA)
- Professional Matplotlib visualizations
- SQL business analysis
- Interactive Power BI dashboard
- Portfolio-ready project structure

---

## 🔮 Future Enhancements

- Sales Forecasting using Machine Learning
- Customer Segmentation
- Profit Analysis Dashboard
- Inventory Analysis
- Interactive Streamlit Dashboard
- Automated Report Generation

---

## 👩‍💻 Author

**Anvitha Ramagiri**

- GitHub: https://github.com/Anvitha-Ramagiri
- LinkedIn: www.linkedin.com/in/anvitha-ramagiri

---

