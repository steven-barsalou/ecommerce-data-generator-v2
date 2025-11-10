
from faker import Faker
from time import process_time
from datetime import datetime
import random

from sqlmodel import Session
from models.models import Customer, Supplier, Product, OrderHeader, OrderLine
from table_loaders.helpers import get_id_list, get_product_prices

def get_fake() -> Faker:
    #create an instance of faker
    fake = Faker()
    #set the Faker locale
    fake['en_US']
    
    return fake
        
def load_all_tables(db_instance: Session, customers_to_generate, suppliers_to_generate, products_to_generate, order_headers_to_generate, order_lines_to_generate):
    load_customers(db_instance, customers_to_generate)    
    load_suppliers(db_instance, suppliers_to_generate)   
    #products depends on suppliers
    load_products(db_instance, products_to_generate)    
    #order headers depends on customers    
    load_order_headers(db_instance, order_headers_to_generate)    
    #order lines depends on order header and product
    load_order_lines(db_instance, order_lines_to_generate)        
        
def load_customers(db_instance: Session, records_to_generate: int):    
    
    fake = get_fake()
    
    #capture process start time before load starts
    load_start = process_time()

    print(f'customer load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')

    counter: int  = 0
    
    for x in range(records_to_generate):
        
        #add counter value in the email to help make fake generated email addresses unique
        email = fake.ascii_email()
        email = email[0:email.index("@")] + str(counter) + email[email.index("@"):]
        
        new_customer = Customer(fake.first_name(), fake.last_name(), email, "1", fake.bothify(text = '##########'), 
                                fake.date_of_birth(minimum_age = 18, maximum_age = 105), fake.street_address(), fake.city(), 
                                fake.state_abbr(), fake.postcode(), 'US')
        
        db_instance.add(new_customer)  
        counter += 1
        #commit every 5000 records as commiting after each record is slow
        if x % 5000 == 0:
            db_instance.commit()
            print(f'progress update: {x} customer records @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    

    #commit one last time
    db_instance.commit()     
    print(f'customer records written to database: {records_to_generate} @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')

    #capture process end time after load ends
    load_end = process_time()

    print("customer load total seconds:", load_end - load_start)
    print(f'customer load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    

def load_suppliers(db_instance: Session, records_to_generate: int):
    
    fake = get_fake()
            
    #capture process start time before load starts
    load_start = process_time()

    print(f'supplier load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    counter: int  = 0
    length = len(str(records_to_generate))
    
    for x in range(records_to_generate):
        
        #add counter value in the email to help make fake generated email addresses unique
        email = fake.ascii_email()
        #strip any numbers faker generates and add the counter value in
        email = email[0:email.index("@")] + str(counter) + email[email.index("@"):]
        
        new_supplier = Supplier(fake.company(), email, fake.bothify(text = '##########'), 
                                fake.street_address(), fake.city(), 
                                fake.state_abbr(), fake.postcode(), 'US')                
        db_instance.add(new_supplier)
        counter += 1
        
        #commit every 5000 records as commiting after each record is slow
        if x % 5000 == 0:
            db_instance.commit()
            print(f'progress update: {x} supplier record @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}s')    
    
    #commit one last time for anyrecords that were not committed at the 5000 mark
    db_instance.commit()     
    print(f'supplier records written to database: {records_to_generate} @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    #capture process end time after load ends
    load_end = process_time()
    
    print("supplier load total seconds:", load_end - load_start)
    print(f'supplier load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    
    
def load_products(db_instance: Session, records_to_generate: int):

    fake = get_fake()
    
    #capture process start time before load starts
    load_start = process_time()

    print(f'supplier load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    supplier_ids = get_id_list(db_instance, 'suppliers')
    if len(supplier_ids) < 1:
        print('there are no supplier loaded to create order lines against')
        return
    
    for x in range(records_to_generate):
        
        #randomly select a supplier id from the set of supplier ids loaded in the db
        supplier_id = supplier_ids[random.randrange(0, len(supplier_ids) - 1)] 
        supplier_mpn = fake.bothify(text = '###-######0')
        name = fake.lexify(text='product name ???? ???? ????')
        description = fake.lexify(text='product description ???? ???? ???? ???? ???? ???? ???? ????')
        price = fake.randomize_nb_elements(number=1100, min=1, max=100000)/100.00    
                
        new_product = Product(supplier_id, supplier_mpn, name, description, price)
        db_instance.add(new_product)  
        
        #commit every 5000 records as commiting after each record is slow
        if x % 5000 == 0:
            db_instance.commit()
            print(f'progress update: {x} product records @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    
    
    #commit one last time for anyrecords that were not committed at the 5000 mark
    db_instance.commit()     
    print(f'product records written to database: {records_to_generate} @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    #capture process end time after load ends
    load_end = process_time()
    
    print("product load total seconds:", load_end - load_start)
    print(f'product load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')   
        
def load_order_headers(db_instance, records_to_generate):

    fake = get_fake()
    
    #capture process start time before load starts
    load_start = process_time()

    print(f'order header load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    customer_ids = get_id_list(db_instance, 'customers')
    if len(customer_ids) < 1:
        print('there are no customers loaded to create order lines against')
        return
    
    for x in range(records_to_generate):
        
        #randomly select a supplier id from the set of supplier ids loaded in the db
        customer_id = customer_ids[random.randrange(0, len(customer_ids) - 1)] 
                
        new_order_header = OrderHeader(customer_id)
        db_instance.add(new_order_header)  
        
        #commit every 5000 records as commiting after each record is slow
        if x % 5000 == 0:
            db_instance.commit()
            print(f'progress update: {x} order header records @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    
    
    #commit one last time for anyrecords that were not committed at the 5000 mark
    db_instance.commit()     
    print(f'order header records written to database: {records_to_generate} @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    #capture process end time after load ends
    load_end = process_time()
    
    print("order header load total seconds:", load_end - load_start)
    print(f'order header load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
                   
def load_order_lines(db_instance, records_to_generate):

    fake = get_fake()
    
    #capture process start time before load starts
    load_start = process_time()

    print(f'order lines load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    prices = get_product_prices(db_instance)

    order_header_ids = get_id_list(db_instance, 'order_headers')
    if len(order_header_ids) < 1:
        print('there are no order headers loaded to create order lines against')
        return      
    
    product_ids = get_id_list(db_instance, 'products')  
    if len(product_ids) < 1:
        print('there are no products loaded to create order lines against')
        return     
    
    #get the legnth of the ids lists to not repeat the call for each record add
    order_header_ids_len = len(order_header_ids)
    product_ids_len = len(product_ids)
    
    for x in range(records_to_generate):
        
        #randomly select a supplier id from the set of supplier ids loaded in the db
        order_header_id = order_header_ids[random.randrange(0, order_header_ids_len - 1)] 
        product_id = product_ids[random.randrange(0, product_ids_len - 1)] 
        quantity_ordered = random.randrange(1, 100)
        quantity_shipped = random.randrange(0, quantity_ordered)
        unit_price = prices[product_id]
                        
        new_order_line = OrderLine(order_header_id, product_id, quantity_ordered, quantity_shipped, unit_price)
        db_instance.add(new_order_line)  
        
        #commit every 5000 records as commiting after each record is slow
        if x % 5000 == 0:
            db_instance.commit()
            print(f'progress update: {x} order lines records @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')    
    
    #commit one last time for anyrecords that were not committed at the 5000 mark
    db_instance.commit()     
    print(f'order line records written to database: {records_to_generate} @ {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')
    
    #capture process end time after load ends
    load_end = process_time()
    
    print("order line load total seconds:", load_end - load_start)
    print(f'order line load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}') 
