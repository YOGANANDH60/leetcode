CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
  RETURN (
    select(
      SELECT salary 
      from (SELECT salary,dense_rank() over (order by salary desc) as r
        FROM Employee
        ORDER BY salary DESC)t
        where r = n 
        limit 1
    )as getNthHighestSalary

  );
END