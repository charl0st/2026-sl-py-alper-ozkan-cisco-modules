DROP USER testdb;
DROP SCHEMA testdb;

CREATE USER testdb WITH PASSWORD 'testdb';
CREATE SCHEMA testdb AUTHORIZATION testdb;
GRANT ALL PRIVILEGES ON SCHEMA testdb TO testdb;

DROP TABLE person;

CREATE TABLE person (
 first_name VARCHAR(100),
 surname VARCHAR(100),
 age INTEGER
);

SELECT * FROM person;