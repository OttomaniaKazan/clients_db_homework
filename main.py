import psycopg2
import token


def connect_to_db():
    conn = psycopg2.connect(database=token.database, user=token.user,
                            password=token.password)
    if conn:
        print('Connection is done!')
        return conn
    else:
        print('Connection failed')
        return None

def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        query_data = f.read()
    return query_data

def create_tables(conn):
    query_data = read_file('scripts/create_db.sql')
    if conn:
        with conn.cursor() as cur:
            try:
                cur.execute(query_data)
                print('All tables is created!')
            except Exception as e:
                conn.rollback()
                print(f'Error: {e}')
            finally:
                conn.commit()

def add_new_client(conn, first_name, last_name, email):
    query_data = read_file('scripts/add_client.sql')
    if conn:
        with conn.cursor() as cur:
            try:
                cur.execute(query_data, (first_name, last_name, email))
                print('Client added successfully!')
            except Exception as e:
                conn.rollback()
                print(f'Error: {e}')
            finally:
                conn.commit()

def get_client_id_by_email(conn, email):
    query_data = read_file('scripts/select_id_by_email.sql')
    with conn.cursor() as cur:
        try:
            cur.execute(query_data, (email,))
            result = cur.fetchone()
            if result:
                return result[0]
            else:
                print('Client not found')
                return None
        except Exception as e:
            conn.rollback()
            print(f'Error getting id: {e}')

def add_phone(conn, email, phone):
    query_data = read_file('scripts/add_phone.sql')
    client_id = get_client_id_by_email(conn, email)
    with conn.cursor() as cur:
        try:
            cur.execute(query_data, (client_id, phone))
            print('Phone is added!')
        except Exception as e:
            conn.rollback()
            print(f'Error when phone add: {e}')
        finally:
            conn.commit()

def update_client_info(conn, client_id, **kwargs):
    if not kwargs:
        print('Not found data for update')
        return

    update_keys = ', '.join(f'{key} = %s' for key in kwargs.keys())
    values = list(kwargs.values())
    values.append(client_id)

    query = f"""
        UPDATE clients SET {update_keys} WHERE client_id=%s;
    """
    with conn.cursor() as cur:
        try:
            cur.execute(query, values)
            print('Data updated!')
        except Exception as e:
            conn.rollback()
            print(f'Update error: {e}')
        finally:
            conn.commit()

def delete_client(conn, client_id):
    query = """
    DELETE FROM clients WHERE client_id=%s;
    """
    with conn.cursor() as cur:
        try:
            cur.execute(query, (client_id,))
            print('Client deleted')
        except Exception as e:
            conn.rollback()
            print(f'Delete error: {e}')
        finally:
            conn.commit()

def delete_phone(conn, client_id, phone):
    query = """
    DELETE FROM phones WHERE client_id = %s AND phone = %s;
    """
    with conn.cursor() as cur:
        try:
            cur.execute(query, (client_id, phone))

            if cur.rowcount > 0:
                conn.commit()
                print('Phone is delete!')
            else:
                conn.rollback()
                print('Phone or client not found')

        except Exception as e:
            conn.rollback()
            print(f'Delete phone error: {e}')

def find_client(conn, first_name='', last_name='', email='', phone=''):
    query = """
    SELECT DISTINCT c.client_id, email
      FROM clients c
      LEFT JOIN phones p ON p.client_id = c.client_id 
    WHERE  c.first_name = %s
       OR  c.last_name = %s
       OR  c.email = %s
       OR  p.phone = %s;
    """
    with conn.cursor() as cur:
        try:
            cur.execute(query, (first_name, last_name, email, phone))
            result = cur.fetchall()
            if result:
                print(result)
            else:
                print('Client or clients not found')
        except Exception as e:
            print(f'Search error: {e}')

def main():
    conn = connect_to_db()

    create_tables(conn)
    add_new_client(conn,'Renata', 'Nasibullina', 'renatan@mail.ru')
    add_new_client(conn, 'Evgeniy', 'Titov', 'titevg@mail.ru')
    add_new_client(conn, 'Daniil', 'Titov', 'dan_bro2409@yandex.ru')
    add_phone(conn, 'renatan@mail.ru', '+79033409399')
    add_phone(conn, 'titevg@mail.ru', '+79033422567')
    update_client_info(conn, 2, email='titevg@gmail.com')
    update_client_info(conn, 2, phone='titevg@gmail.com')
    delete_client(conn, 2)
    add_new_client(conn, 'Evgeniy', 'Titov', 'titevg@mail.ru')
    delete_phone(conn, 4, '+79033422567')
    add_phone(conn, 'titevg@mail.ru', '+79033422567')
    find_client(conn, phone='+79033422567')

    conn.close()

if __name__ == "__main__":
    main()