from database.connection import get_db_connection


def run_migrations():

    conn = get_db_connection()
    cursor = conn.cursor()

    with open("database/schema.sql", "r") as f:
        sql = f.read()

    statements = sql.split(";")

    for statement in statements:
        statement = statement.strip()

        if statement:
            cursor.execute(statement)

    conn.commit()

    cursor.close()
    conn.close()

    print("Migration completed successfully!")


if __name__ == "__main__":
    run_migrations()