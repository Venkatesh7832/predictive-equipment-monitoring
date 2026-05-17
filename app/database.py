## Database functions for storing predictions

## -> database connection, table creation, and inserting predictions
import mysql.connector

def connect_db():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="password",
        database="equipment_monitoring"
    )

    return conn

## inserting predictions into MySQL database
def insert_prediction(
    air_temperature,
    process_temperature,
    rpm,
    torque,
    tool_wear,
    prediction
):

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    INSERT INTO predictions
    (
        air_temperature,
        process_temperature,
        rpm,
        torque,
        tool_wear,
        prediction
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        air_temperature,
        process_temperature,
        rpm,
        torque,
        tool_wear,
        prediction
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()
    
