-- Create schema if not exists
CREATE SCHEMA IF NOT EXISTS test_conn;

-- Create test_user table
CREATE TABLE IF NOT EXISTS test_conn.test_user (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    email VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insert some sample data (will raise error on duplicate)
INSERT INTO test_conn.test_user (username, email) VALUES
    ('john_doe', 'john@example.com'),
    ('jane_smith', 'jane@example.com'),
    ('bob_wilson', 'bob@example.com');