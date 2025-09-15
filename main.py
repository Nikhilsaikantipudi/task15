import pandas as pd
from extract import extracted_text  # or use extracted_text() if it's a function
from transform import clean_text,resume_data
from load import connect_to_sql, insert_data  # if you want to use insert_data

def main():
    # 1️⃣ Connect to SQL
    sql_engine = connect_to_sql()  # your SQL Server connection
    
    # 2️⃣ Extract text
    text = extracted_text  # if it's a string
    # text = extracted_text()  # if it's a function
    
    # 3️⃣ Transform text
    transformed_text = clean_text(text)
    
    # 4️⃣ Convert to DataFrame
    df = pd.DataFrame([resume_data])
    
    # 5️⃣ Insert into SQL
    table_name = "resume"  # replace with your table name
    df.to_sql(name=table_name, con=sql_engine, if_exists='replace', index=False)
    
if __name__ == "__main__":
    main()
