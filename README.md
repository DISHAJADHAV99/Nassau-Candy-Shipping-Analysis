# 🍬 Factory-to-Customer Shipping Route Efficiency Analysis

## Project Overview
This project analyzes factory-to-customer order data for Nassau Candy Distributor to understand order distribution, factory performance, shipping methods and shipping lead-time patterns.

An interactive Streamlit dashboard presents key performance indicators (KPIs) and visual insights to support business analysis.

## Business Objectives
- Analyze factory-wise order distribution.
- Compare average shipping lead times across factories.
- Understand shipping mode distribution.
- Identify states with high long-interval order counts.
- Analyze monthly order trends.
- Present findings through an interactive dashboard.

## Tools & Technologies
- **Python:** Data processing and analysis
- **SQL:** Data querying and business analysis
- **Databricks:** Data processing and analytical tables
- **Pandas:** Data cleaning and manipulation
- **Altair:** Data visualization
- **Streamlit:** Interactive dashboard development

## Key Performance Indicators

| KPI | Result |
|---|---:|
| Total Orders | 8,549 |
| Total Sales | $141,783.63 |
| Total Customers | 5,044 |
| Long Interval Orders | 2,844 |
| Long Interval Percentage | 33.27% |
| Average Lead Time | 1,320.84 days |

## Key Findings
- Lots O Nuts has the highest order volume.
- California has the highest count of long-interval orders.
- 33.27% of orders exceed the selected 1,300-day lead-time threshold.
- The dashboard compares four shipping modes: First Class, Same Day, Second Class and Standard Class.
- Monthly order trends are analyzed across 2024 and 2025.

## Dashboard Features
- Interactive factory filters.
- Shipping mode filters.
- Order date range filter.
- Business KPI cards.
- Factory-wise order analysis.
- Factory-wise average lead-time analysis.
- Shipping mode distribution.
- State-wise long-interval analysis.
- Monthly order trend.
- Dataset preview.

## Project Structure

```text
Nassau_Candy_Project/
│
├── Streamlit_App/
│   ├── app.py
│   └── data/
│       └── nassau_candy_streamlit_data.csv
│
├── Business_Insights.md
├── README.md
└── Nassau_Candy_Dashboard.png
```

## Data Quality Limitation
The dataset contains order dates from 2024–2025 and shipping dates from 2026–2030. Therefore, calculated lead times should be treated as dataset-based analytical results, not verified real-world delivery performance.

The 1,300-day threshold is a project-defined analytical cutoff.

## How to Run the Dashboard

Install the required libraries:

```bash
pip install streamlit pandas altair
```

Navigate to the Streamlit application folder:

```bash
cd Streamlit_App
```

Run the application:

```bash
python -m streamlit run app.py
```

## Conclusion
This project demonstrates the application of Python, SQL, Databricks and Streamlit in business data analysis, data visualization and interactive dashboard development.