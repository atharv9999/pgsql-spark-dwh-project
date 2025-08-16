-- Production Database

-- Products table
CREATE TABLE Products(
	pid VARCHAR(50) NOT NULL, pname VARCHAR(255) NOT NULL, category VARCHAR(100) NOT NULL, 
	subcategory VARCHAR(100), brand VARCHAR(100), base_price DECIMAL(10,2) NOT NULL, 
	PRIMARY KEY(pid)
);
	
-- Locations table
CREATE TABLE Locations(
	locid VARCHAR(50) NOT NULL, city VARCHAR(100), state_region VARCHAR(100), country VARCHAR(100), 
	PRIMARY KEY(locid)
);
	
-- Customers Table
CREATE TABLE Customers(
	cid VARCHAR(50) NOT NULL, cname VARCHAR(255) NOT NULL, email VARCHAR(255) NOT NULL, 
	gender VARCHAR(20), age INT, signup_date DATE, locid VARCHAR(50) NOT NULL, 
	PRIMARY KEY(cid), 
	FOREIGN KEY(locid) REFERENCES Locations(locid)
);

-- Sales Transaction Table
CREATE TABLE Transactions(
	tid VARCHAR(50) NOT NULL, cid VARCHAR(50) NOT NULL, pid VARCHAR(50) NOT NULL, 
	quantity INT DEFAULT 1, amount DECIMAL(10,2), tdate DATETIME NOT NULL,
	channel VARCHAR(50), payment_type VARCHAR(50), locid VARCHAR(50),
	PRIMARY KEY(tid), 
	FOREIGN KEY(cid) REFERENCES Customers(cid),
	FOREIGN KEY(pid) REFERENCES Products(pid), 
	FOREIGN KEY(locid) REFERENCES Locations(locid)
);