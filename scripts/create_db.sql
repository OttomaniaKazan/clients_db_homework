BEGIN;

-- Drop an existing tables
DROP TABLE IF EXISTS phones;

DROP TABLE IF EXISTS clients;

-- Create tables if not exists
CREATE TABLE IF NOT EXISTS clients (
    client_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    UNIQUE (email)
);
CREATE TABLE IF NOT EXISTS phones (
    phone_id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    client_id INT NOT NULL REFERENCES clients(client_id) ON DELETE CASCADE,
    phone TEXT CHECK (phone ~ '^\+\d{7,15}$'),
    UNIQUE (client_id, phone)
);