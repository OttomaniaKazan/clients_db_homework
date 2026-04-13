BEGIN;

INSERT INTO phones (client_id, phone)
VALUES (%s, %s);