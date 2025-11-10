# ecommerce-data-generator

---

this program creates the following tables in postgres and loads them with fake data to mimic an ecommecerce database setup.  the database handlers/ORM is SQLModel, which is built on SQLAlchemey.
- customers
- suppliers
- products
- order_headers
- order_lines

to run this program:
1. update the .env file with the parameters to your backend postgres database
2. create your virtual environment with 'python -m venv venv'
3. install the required libraries to run the program 'pip install requirements.txt'
4. run the program with 'python main.py' or 'python3 main.py'