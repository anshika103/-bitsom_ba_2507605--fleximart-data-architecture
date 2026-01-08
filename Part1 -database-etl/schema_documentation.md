Task 1.2: Database Schema Documentation
1. Entity-Relationship Description
ENTITY: customers

Purpose: Stores comprehensive customer profiles including contact details and geographic data.

Attributes:

customer_id: Unique identifier and Primary Key (Auto-incremented).

first_name: Customer's first name.

last_name: Customer's last name.

email: Unique contact email; nulls handled by ETL script.

phone: Standardized mobile number in +91-XXXXXXXXXX format.

city: Primary city of residence.

registration_date: Standardized date of account creation.

Relationships: One customer can place MANY orders (1:M relationship).

ENTITY: products

Purpose: Maintains the inventory catalog, pricing, and category classification.

Attributes:

product_id: Unique product identifier (Primary Key).

product_name: Name of the item.

category: Standardized category names (Proper Case).

price: Unit price of the product.

stock_quantity: Current inventory levels; null values defaulted to 0.

Relationships: One product can be sold in MANY transactions (1:M relationship).

ENTITY: sales

Purpose: Records granular transaction data including quantity sold and pricing at time of purchase.

Attributes:

transaction_id: Unique ID for each sale.

customer_id: Reference to the customer (Foreign Key).

product_id: Reference to the product (Foreign Key).

quantity: Number of units purchased.

unit_price: Price per unit at the time of sale.

transaction_date: Standardized date of the transaction.

Relationships: Links the customers and products tables.
2. Normalization Explanation (3NF)
The FlexiMart database design is optimized for the Third Normal Form (3NF) to ensure data integrity and minimize redundancy.

Functional Dependencies: Every non-key attribute in the schema is functionally dependent solely on the primary key. For example, in the customers table, the email and phone are strictly determined by the customer_id. There are no transitive dependencies; for instance, the sales table does not store the product_name or category, but instead uses the product_id to reference that data from the products table.
. Sample Data Representation
Table: customers | customer_id | first_name | email | phone | | :--- | :--- | :--- | :--- | | 1 | Rahul | r.sharma@email.com | +91-9876543210 | | 2 | Anjali | a.verma@email.com | +91-8877665544 |

Table: products | product_id | product_name | category | price | | :--- | :--- | :--- | :--- | | 101 | Smartphone | Electronics | 45000.00 | | 102 | Denim Jacket | Fashion | 2500.00 |

Table: sales | transaction_id | customer_id | product_id | quantity | unit_price | | :--- | :--- | :--- | :--- | :--- | | T001 | 1 | 101 | 1 | 45000.00 | | T002 | 2 | 102 | 2 | 2500.00 |