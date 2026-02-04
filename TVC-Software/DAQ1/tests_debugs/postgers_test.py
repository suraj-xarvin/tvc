import psycopg2
try:
    conn = psycopg2.connect(database='TVC_logs', user='postgres', password='admin123', host='10.10.5.59', port='5432')
    cur = conn.cursor()

except Exception as error:
    print(error)