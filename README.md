# 🛍️ E-Commerce Business Intelligence & Data Analytics

<h1 align="center">📊 E-Commerce Business Intelligence Dashboard</h1>

<p align="center">
  <b>Turning Raw E-Commerce Data into Meaningful Business Insights</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" />
  <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
</p>

---

## 🌟 Project Overview

This project focuses on analysing Brazilian e-commerce data to understand business performance, customer purchasing behaviour, product sales, payment preferences, and delivery performance.

Using **Python, SQL, and Microsoft Power BI**, raw transactional data is transformed into clean datasets, meaningful analytical results, and interactive business dashboards.

The objective is to demonstrate how data analytics can help businesses understand their customers, monitor performance, identify trends, and make data-driven decisions.

## 🎯 Project Objectives

- 📈 Analyse overall e-commerce sales performance.
- 👥 Understand customer purchasing behaviour.
- 🛒 Identify top-performing product categories.
- 💳 Analyse payment methods and transaction values.
- 🚚 Evaluate delivery performance and delays.
- 🔍 Segment customers using RFM analysis.
- 📊 Analyse customer retention using cohort analysis.
- 💡 Present business insights through interactive dashboards.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data cleaning and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualization |
| SQL | Business queries and analysis |
| SQLite | Database management |
| Power BI | Interactive dashboards |
| Jupyter Notebook | Exploratory data analysis |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Ecommerce_Business_Intelligence/
│
├── Dataset/
│   ├── Raw/
│   └── Cleaned/
│
├── Python_Analysis/
│   └── run_analysis.py
│
├── SQL Queries/
│   ├── 02_Basic_Business_Analysis.sql
│   └── 03_Advanced_SQL_Analysis.sql
│
├── Visualizations/
│
├── PowerBI_Dashboard/
│   └── Olist_Ecommerce_Dashboard.pbix
│
├── Project_Documentation/
│
├── requirements.txt
├── README.md
└── olist_analytics.db
```

## 🔄 Project Workflow

<p align="center">
  <img src="https://img.shields.io/badge/01-Data_Collection-blue?style=for-the-badge" />
  ➜
  <img src="https://img.shields.io/badge/02-Data_Cleaning-purple?style=for-the-badge" />
  ➜
  <img src="https://img.shields.io/badge/03-SQL_Analysis-orange?style=for-the-badge" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/04-Data_Visualization-green?style=for-the-badge" />
  ➜
  <img src="https://img.shields.io/badge/05-Power_BI_Dashboard-yellow?style=for-the-badge" />
</p>

### 1️⃣ Data Collection & Cleaning – Python

- Imported the Olist e-commerce datasets.
- Handled duplicate records and missing values.
- Converted date columns into appropriate formats.
- Translated product categories into English.
- Created cleaned datasets for further analysis.

### 2️⃣ Exploratory Data Analysis – Python

- Analysed sales and order trends.
- Explored product category performance.
- Examined customer behaviour.
- Created charts to understand business patterns.

### 3️⃣ SQL Business Analysis

Performed SQL queries using SQLite to analyse:

- Total orders and delivered orders.
- Revenue and average order value.
- Monthly sales performance.
- Top product categories.
- Payment method distribution.
- Customer purchasing patterns.
- Delivery performance by state.
- Customer segmentation.

### 4️⃣ Advanced Analytics

**RFM Analysis (Recency, Frequency, Monetary)**

Segmented customers based on their latest purchase, purchasing frequency, and spending value.

Customer segments include:

- 🏆 Champions
- 💎 Loyal Customers
- 🌱 New Customers
- ⚠️ At Risk
- 💤 Hibernating
- ⭐ Potential Loyalists

**Cohort Analysis**

Analysed customer retention patterns based on customers' first purchase month and their subsequent purchasing activity.

### 5️⃣ Power BI Dashboard

Developed interactive dashboard pages to present business performance visually.

| Dashboard Page | Key Analysis |
|---|---|
| 📊 Sales Overview | Revenue, orders, customers, monthly trends and categories |
| 👥 Customer Analysis | Customer segments, spending and purchase behaviour |
| 🚚 Delivery Performance | Average delivery time and late orders by state |
| 💡 Business Insights | Cohort retention and business findings |

## 📸 Dashboard Preview

> Add your actual Power BI dashboard screenshots in the `Project_Documentation` folder and replace the image paths below.

### 📊 Sales Overview

![Sales Overview](Project_Documentation/sales_overview.png)

### 👥 Customer Analysis

![Customer Analysis](Project_Documentation/customer_analysis.png)

### 🚚 Delivery Performance

![Delivery Performance](Project_Documentation/delivery_performance.png)

## 📈 Key Business Metrics

The project calculates the following metrics:

- Total Orders
- Delivered Orders
- Cancelled Orders
- Unique Customers
- Delivered Item Revenue
- Average Order Value
- Late Orders
- Late Delivery Percentage
- Average Delivery Time

**Note:** Revenue in this project represents delivered item revenue. It is not net profit because product costs and other operating expenses are not available in the dataset.

## 🚀 How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Ecommerce-Business-Intelligence.git
```

### Step 2: Open the project folder

```bash
cd Ecommerce-Business-Intelligence
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add the dataset

Download the Olist Brazilian E-Commerce dataset from:

[📥 Download Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Place the nine original CSV files inside:

```text
Dataset/Raw/
```

### Step 6: Run Python analysis

```bash
python Python_Analysis/run_analysis.py
```

The script generates cleaned datasets, analytical CSV files, visualizations, and the SQLite database.

### Step 7: Explore SQL analysis

Open `olist_analytics.db` using DB Browser for SQLite and execute the SQL queries from the `SQL Queries` folder.

### Step 8: Open the Power BI dashboard

Open:

```text
PowerBI_Dashboard/Olist_Ecommerce_Dashboard.pbix
```

Explore the dashboard pages and interactive visualizations.

## 📚 Dataset Information

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** Kaggle

**Time Period:** 2016–2018

The dataset contains information about customers, orders, order items, products, payments, reviews, sellers, and geographical locations.

[Explore the Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

## 🔮 Future Improvements

- Build predictive models for customer behaviour.
- Forecast future sales trends.
- Develop customer churn prediction.
- Analyse product recommendations.
- Automate data refresh and reporting.
- Deploy an interactive analytics application.

## 👩‍💻 Author

**Manya Gautam**

Electronics and Communication Engineering Student  
Interested in Data Analytics, Business Intelligence, and Technology.

<p align="center">
  <b>⭐ If you find this project interesting, consider giving it a star!</b>
</p>

<p align="center">
  Used Python, SQL & Power BI
</p>