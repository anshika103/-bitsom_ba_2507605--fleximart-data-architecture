star_schema_design.md
Task 3.1: FlexiMart Star Schema Design Documentation
Section 1: Schema Overview
This star schema is designed to analyze historical sales patterns for FlexiMart by separating business processes (Facts) from descriptive attributes (Dimensions).

FACT TABLE: fact_sales
Grain: One row per product per order line item.

Business Process: Sales transactions.

Measures (Numeric Facts):

quantity_sold: Number of units sold.

unit_price: Price per unit at the time of sale.

discount_amount: Discount applied to the line item.

total_amount: Final amount calculated as (quantity × unit_price - discount).

Foreign Keys:

date_key → dim_date.

product_key → dim_product.

customer_key → dim_customer.

DIMENSION TABLE: dim_date
Purpose: Date dimension for time-based analysis.

Type: Conformed dimension.

Attributes:

date_key (PK): Surrogate key (integer, format: YYYYMMDD).

full_date: Actual date.

day_of_week: Name of the day (e.g., Monday, Tuesday).

month: Numeric month (1-12).

month_name: Full month name (e.g., January).

quarter: Fiscal quarter (Q1, Q2, Q3, Q4).

year: Calendar year (e.g., 2023, 2024).

is_weekend: Boolean flag for weekend identification.

DIMENSION TABLE: dim_product
Purpose: Descriptive attributes of products sold on FlexiMart.

Type: Slowly Changing Dimension (SCD Type 1).

Attributes:

product_key (PK): Surrogate key (integer).

product_id: Original business ID from the source system.

product_name: Name of the product.

category: Top-level category (e.g., Electronics, Fashion).

subcategory: Detailed classification (e.g., Smartphones, Laptops).

brand: Manufacturer or brand name.

current_price: Current retail price in the catalog.

DIMENSION TABLE: dim_customer
Purpose: Stores demographic and contact information for FlexiMart customers.

Type: Slowly Changing Dimension (SCD Type 2).

Attributes:

customer_key (PK): Surrogate key (integer).

customer_id: Original business ID from the CRM system.

first_name: Customer's first name.

last_name: Customer's last name.

email: Contact email address.

city: Primary city of residence.

state: State/Province for geographic analysis.

registration_date: Date the customer joined FlexiMart.

## Section 2: Design Decisions

### **Granularity Choice**
The granularity of this schema is set at the **transaction line-item level** (one row per product per order). This level was chosen because it provides the most atomic data possible. By capturing sales at this detail, FlexiMart can perform precise analytics, such as identifying which specific products are frequently discounted or tracking individual product performance within large multi-item orders. Lower granularity (like order-level) would hide these crucial details.

### **Surrogate Keys vs. Natural Keys**
**Surrogate keys** (integers) are used instead of natural keys (like alphanumeric product IDs) to ensure high performance and structural stability. Natural keys from source systems can change due to business logic updates, which would break historical links in a warehouse. Surrogate keys provide a permanent, unchanging link. Additionally, PostgreSQL can join integer-based surrogate keys much faster than string-based natural keys, significantly reducing query time for large datasets.

### **Drill-down and Roll-up Operations**
This design fully supports multidimensional analysis. **Roll-up** operations are possible by aggregating line-item facts into higher-level summaries, such as total revenue per "Category" or "Year" using the attributes in the dimension tables. Conversely, **drill-down** operations allow users to start at a high-level summary (e.g., Total Electronics Sales) and navigate down into specific "Subcategories," "Brands," or individual "Dates" to find the root cause of sales trends.