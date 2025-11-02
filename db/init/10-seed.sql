-- Runs only when the data directory is empty (first boot of the volume)
CREATE USER IF NOT EXISTS 'catalog_user'@'%' IDENTIFIED BY 'StrongRoot^!123';
ALTER USER 'catalog_user'@'%' IDENTIFIED WITH mysql_native_password BY 'StrongRoot^!123';
GRANT ALL PRIVILEGES ON catalog_db.* TO 'catalog_user'@'%';
FLUSH PRIVILEGES;
