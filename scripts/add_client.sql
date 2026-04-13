BEGIN;

INSERT INTO clients (first_name, last_name, email)
VALUES (%s, %s, %s);