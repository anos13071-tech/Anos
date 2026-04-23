# CREATE TABLE samsung(brend VARCHAR(50),  model VARCHAR(50),  cpu VARCHAR(50),  frequeny REAL,  ram INT,  os VARCHAR(50), price INT);
# INSERT INTO samsung VALUES("Apple", "MacBook Pro", "Apple M2", 3.5, 16, "macOS", 2500),
#                           ("ASUS", "ZenBook 14", "Intel Core i7", 4.7, 16, "Windows 11", 1500),
#                           ("HP", "Pavilion 15", "AMD Ryzen 5", 4.0, 8, "Windows 10", 900),
#                           ("Dell", "XPS 13", "Intel Core i5", 4.2, 8, "Ubuntu 20.04", 1200),
#                           ("Lenovo", "ThinkPad X1", "Intel Core i7", 4.8, 16, "Windows 11", 2000),
#                           ("Acer", "Aspire 5", "AMD Ryzen 3", 3.6, 4, "Windows 10", 600),
#                           ("MSI", "GF63 Thin", "Intel Core i5", 4.5, 8, "Windows 11", 1100);
# 1
# SELECT * FROM samsung ORDER by price DESC LIMIT 1;
# 2
# SELECT * FROM samsung ORDER by price ASC LIMIT 1;
# 3
# SELECT frequeny FROM samsung WHERE price BETWEEN 400 and 1200  and cpu  LIKE "%Intel%" ORDER by frequeny;
# 4
# SELECT * FROM samsung WHERE brend LIKE "%Apple%";
# 5
# SELECT * FROM samsung WHERE os LIKE "%Windows%" and ram = 8 and  brend LIKE "%ASUS%";