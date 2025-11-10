
from time import process_time
from datetime import datetime
from db.connect import get_db, create_tables, drop_tables
from table_loaders.loaders import load_all_tables

def main():

    #drop and recreate tables
    drop_tables()
    create_tables()
    
    #capture process start time before load starts
    load_start = process_time()
    
    print(f'database load start time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')   
    #get database connection generator
    db_gen = get_db()
    #generate a database conn connection
    db = next(db_gen)
    
    print("successfully connected to database")      
    
    #load all tables with the specified about of records
    load_all_tables(db, 1000000, 20000, 65000, 5000000, 15000000)
    
    #close communication with the database
    db.close()
    print('database connection has been closed')
    #capture process end time after load ends
    load_end = process_time()    

    
    print("database load total seconds:", load_end - load_start)
    print(f'database load end time: {datetime.now().strftime("%m/%d/%Y, %H:%M:%S")}')        

       
#if calling the file/module directly, run the main function, otherwise
#do not run it (e.g. if this module was being imported)        
if __name__ == '__main__':
    main()