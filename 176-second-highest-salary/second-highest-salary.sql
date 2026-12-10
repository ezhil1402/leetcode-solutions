# Write your MySQL query statement below
select max(salary) as secondhighestsalary
from employee
where salary<(select max(distinct salary) from employee);