# Employee Management System - Python + MySQL

A complete Employee Management System built using Python and MySQL. Manage employees, attendance, leaves, salary and performance from one menu-driven application.

# Features
- Add / Search / Update / Delete Employee
- Role-Based Login - Admin can Add & Delete, Users can View
- Salary Calculation - Total salary of all employees
- Department Management - View all employee details
- Employee Performance Report - Total, Average, Highest, Lowest Salary
- Branch Wise Chart - Chennai, Coimbatore, Madurai, Bangalore using Matplotlib
- Mark Attendance - Present / Absent
- Apply Leave - Leave history + leave count update

# Tech Stack
- Python
- MySQL (PyMySQL + MySQL Connector)
- Matplotlib

# Database Setup
Database name: `employee`
Tables: `details`, `attendance`, `leaves`, `users`

# How to Run
1. pip install pymysql mysql-connector-python matplotlib
2. Create database `employee` in MySQL
3. Update DB password in code
4. python employee_management.py
