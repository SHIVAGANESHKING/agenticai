CREATE TABLE personnel (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    position VARCHAR(100)
);

INSERT INTO personnel (name, email, position) VALUES
('John Doe', 'john.doe@example.com', 'Software Engineer'),
('Jane Smith', 'jane.smith@example.com', 'Project Manager'),
('Peter Jones', 'peter.jones@example.com', 'Data Scientist');
