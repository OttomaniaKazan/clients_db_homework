BEGIN;

SELECT client_id
  FROM clients c 
 WHERE c.email = %s;