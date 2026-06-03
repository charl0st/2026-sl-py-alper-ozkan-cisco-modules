import psycopg2

# Database connection parameters
db_params = {
    "host": "localhost",
    "database": "postgres",
    "user": "testdb",
    "password": "testdb",
    "port": "5432"
}

def fetch_data_from_db(params):
    connection = None
    try:
        # 1. Connect to the database
        connection = psycopg2.connect(**params)
        cursor = connection.cursor()

        # 2. Define the SELECT query using a multiline string
        # This keeps the code clean and readable!
        query = """
        SELECT 
            first_name, 
            surname, 
            age 
        FROM person 
        WHERE age > 18
        ORDER BY surname ASC;
        """

        # 3. Execute the query
        cursor.execute(query)

        # 4. Fetch all results
        rows = cursor.fetchall()

        print("--- Query Results ---")
        for row in rows:
            # Printing each column from the row
            print(f"Name: {row[0]}, Surname: {row[1]}, Age: {row[2]}")

    except psycopg2.Error as e:
        print(f"Database error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        # 5. Close the connection
        if connection:
            cursor.close()
            connection.close()
            print("--- Database connection closed ---")

if __name__ == "__main__":
    fetch_data_from_db(db_params)