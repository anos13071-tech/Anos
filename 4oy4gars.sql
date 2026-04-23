CREATE TABLE talabalar (id INT,name VARCHAR(50),age INT,ball INT);
INSERT INTO talabalar VALUES (1,"Aziz",18,94),
                     (2,"Davlat",19,98),
                     (3,"Akbar",20,100),
                     (4,"Abror",21,88);

SELECT * FROM talabalar WHERE ball BETWEEN 90 AND 101 ORDER BY name;
SELECT * FROM talabalar WHERE ball BETWEEN 70 and 90 ORDER by age DESC;
-- ----------------------------------------------------------

CREATE TABLE taomlar (id INT,taom_nomi VARCHAR(50),taom_masaliqlari VARCHAR(50));
INSERT INTO taomlar VALUES (1,"shashliy","gusht"),
(2,"somsa","gush,hamir"),
(3,"manti","gush hamir"),
(4,"osh","gush,guruch,sabzi"),
(5,"asarti","gush,kartoshka,piyoz,pamidor");
SELECT * FROM taomlar WHERE taom_nomi LIKE "%a";
SELECT * FROM taomlar WHERE taom_masaliqlari LIKE "%guruch%";
------------------------------------------------------------------
CREATE TABLE Talaba (id INT,name VARCHAR(50),age DATE,ball INT);
INSERT INTO Talaba VALUES (1,"Aziz","2007-03-10",94),
                     (2,"Davlat","2006-01-04",98),
                     (3,"Akbar","2004-04-14",100),
                     (4,"Abror","2000-11-21",88);

SELECT * FROM Talaba WHERE MONTH(age) IN (4,2,12);