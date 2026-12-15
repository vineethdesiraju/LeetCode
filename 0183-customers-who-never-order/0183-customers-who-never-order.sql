# Write your MySQL query statement below
SELECT
c.name As Customers
FROM Customers AS c
LEFT JOIN Orders o
ON o.customerId=c.id
WHERE o.id IS NULL
