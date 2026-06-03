import csv
import psycopg2

# Database connection parameters
db_params = {
    "host": "localhost",
    "database": "postgres",
    "user": "testdb",
    "password": "testdb",
    "port": "5432"
}


def insert_data_from_csv_to_postgres(csv_file_path, db_params):
    """Inserts data from a CSV file into a PostgreSQL table."""
    connection = None
    try:
        connection = psycopg2.connect(**db_params)
        cursor = connection.cursor()

        with open(csv_file_path, 'r', newline='', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            next(csv_reader)  # Skip the header row

            for row in csv_reader:
                # Basic validation: ensure row has exactly 3 columns
                if len(row) != 3:
                    print(f"Skipping invalid row (wrong column count): {row}")
                    continue

                first_name, surname, age = row
                try:
                    cursor.execute(
                        "INSERT INTO person (first_name, surname, age) VALUES (%s, %s, %s)",
                        (first_name, surname, int(age))
                    )
                except ValueError:
                    print(f"Error: Invalid age '{age}' in row: {row}. Skipping row.")
                    continue

            connection.commit()
            print("Data inserted successfully.")

    except psycopg2.Error as e:
        print(f"Database error: {e}")
        if connection:
            connection.rollback()
    except FileNotFoundError:
        print(f"Error: CSV file '{csv_file_path}' not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        if connection:
            connection.rollback()
    finally:
        if connection:
            cursor.close()
            connection.close()
            print("Database connection closed.")


if __name__ == "__main__":
    # Ensure this file exists in your directory
    csv_file_path = "people.csv"
    insert_data_from_csv_to_postgres(csv_file_path, db_params)