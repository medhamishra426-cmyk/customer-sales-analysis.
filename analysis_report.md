# Customer Sales Analysis Report

**Author:** Medha Mishra
**Data period:** January 1 to April 9, 2024 (sales); 500 customers (churn)

## 1. Executive Summary

Across 100 transactions, total revenue was 12,365,048 from 100 customers. Laptops generated the most revenue, North was the highest-revenue region, and March was the strongest month. Churn analysis of 500 customers shows that month-to-month contracts churn at about five times the rate of one-year contracts. The sales and churn datasets could not be linked, so each is analyzed separately.

## 2. Data and Limitations

The sales file contains 100 rows and 7 columns with no missing values. Total_Sales equals Quantity × Price on every row. The churn file contains 500 customers and 9 columns with no missing values.

The customer IDs in the two files do not overlap (CUST001–CUST100 in sales, C00001–C00500 in churn). A merge on customer ID returned 0 matches, so no combined analysis was possible.

Each sales customer appears once, so repeat purchase and retention rates cannot be measured from sales data. The sales period covers 3.3 months, and April includes only nine days.

Unit prices differ across rows for the same product, which suggests the data may be synthetic. Revenue figures should be treated as illustrative.

## 3. Methodology

The analysis was carried out in a Google Colab notebook using pandas for all data manipulation. Steps were: loading and validating data, creating features (month, weekday, price band), aggregating by customer, region, product, and month, building a region × product pivot table, attempting a merge, analyzing churn, and producing five visualizations.

## 4. Key Findings

**Customers.** The top 10 customers each placed one order, ranging from 304,465 to 373,932. The average order value is 123,650. The highest-value customer is CUST016 at 373,932.

**Regions.** North generated the most revenue at 3,983,635, followed by South at 3,737,852. West generated the least at 2,123,922 and has the lowest average order value at 81,689.

**Products.** Laptops led with 3,889,210 in revenue from 136 units, followed by Tablets at 2,884,340 and Phones at 2,859,394. Headphones (1,384,033) and Monitors (1,348,071) had the lowest revenue.

**Regional product mix.** North is driven by laptops (1,798,206). South leads in phones (1,471,428) and also has strong laptop sales (1,373,120). East is led by tablets (859,634). West has the most evenly spread mix across products.

**Monthly trend.** Revenue was 4,120,524 in January, 2,656,050 in February, and 4,485,006 in March. April (1,103,468) covers only nine days and should not be read as a decline.

**Churn.** The overall churn rate is 10.6%. Month-to-month contracts churn at 20.6%, compared with 6.9% for two-year contracts and 4.3% for one-year contracts. By payment method, credit card customers churn at 13.5%, electronic check at 11.0%, and bank transfer at 6.9%.

## 5. Recommendations

1. **Move month-to-month customers to longer contracts.** The gap between 20.6% and 4.3% churn is large enough that a modest incentive to switch to annual plans would likely pay back.
2. **Encourage automatic bank transfer payments.** This payment method has the lowest churn of the three.
3. **Focus inventory and marketing on laptops in North and phones in South**, where demand is concentrated.
4. **Investigate low average order value in West** before deciding whether to invest there. The cause could be pricing, product mix, or customer profile.
5. **Collect repeat-purchase data.** Without it, retention and cross-selling cannot be measured. This is the most important gap to close.

## 6. Next Steps

- Obtain a customer file with IDs matching the sales data so the two datasets can be joined. The task page link (bit.ly/customer-sales-data) is the first place to check.
- Extend the sales period to at least 12 months to assess seasonality properly.
- Confirm whether unit prices reflect real pricing before using revenue figures for decisions.
