--Create Database ecommerce;

Create Table customers
(
    id Bigserial,
    first_name Varchar(50) Not Null,
    last_name Varchar(50) Not Null,
    email Varchar(200) Unique,
    phone_country_code Varchar(4),
    phone_number Varchar(20),
    date_of_birth Date,
    join_date Date,
    "address" Varchar(120),
    city Varchar(100),
    "state" Varchar(5),
    postal_code Varchar(10),
    country_code Char(2),
    created_timestamp Timestamp With Time Zone DEFAULT CURRENT_TIMESTAMP,
    Primary Key (id)
);


Create Table suppliers
(
    id Bigserial,
    "name" Varchar(255),
    email Varchar(200) Unique,
    phone_country_code Varchar(4),
    phone_number Varchar(20),                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
    "address" Varchar(120),
    city Varchar(100),
    "state" Varchar(5),
    postal_code Varchar(10),
    country_code Char(2),
    created_timestamp Timestamp With Time Zone DEFAULT CURRENT_TIMESTAMP,
    Primary Key (id)
);

Create Table products
(
    id Bigserial,
    supplier_id Bigint Not Null,
    supplier_mpn Varchar(50) Not Null,
    "name" Varchar(255),
    "description" Varchar(2000),
    price Money,
    logical_delete Boolean DEFAULT false,
    created_timestamp Timestamp With Time Zone DEFAULT CURRENT_TIMESTAMP,
    Primary Key (id)
);

Create Table order_headers
(
    id Bigserial,
    customer_id Bigint Not Null,
    created_timestamp Timestamp With Time Zone DEFAULT CURRENT_TIMESTAMP,
    Primary Key (id)
);

Create Table order_lines
(
    id Serial Not Null,
    order_header_id Bigint Not Null,
    product_id Bigint,
    quantity_ordered Int,
    quantity_shipped Int,
    unit_price Money,
    created_timestamp Timestamp With Time Zone DEFAULT now(),    
    Primary Key (id, order_header_id)
);

