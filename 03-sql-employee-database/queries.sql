
-- 1. Display all employees
SELECT * FROM employees;

-- 2. Find employees in IT department
SELECT *
FROM employees
WHERE department = 'IT';

-- 3. Sort employees by salary
SELECT name, salary
FROM employees
ORDER BY salary DESC;

-- 4. Calculate average salary
SELECT AVG(salary) AS average_salary
FROM employees;

-- 5. Count employees by department
SELECT department, COUNT(*) AS total_employees
FROM employees
GROUP BY department;

-- 6. Find departments with average salary above 6 million
SELECT department, AVG(salary) AS average_salary
FROM employees
GROUP BY department
HAVING AVG(salary) > 6000000;

-- 7. Find employees with salary between 6 and 8 million
SELECT name, salary
FROM employees
WHERE salary BETWEEN 6000000 AND 8000000;
