import pymysql
print("="*80)
print("EMPLOYEE MANAGEMENT SYSTEM".center(85))
print("="*80)

def get_con():
    return pymysql.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="employee"
)

def Add_employee():
    con=get_con()
    cur=con.cursor()
    eid=int(input("enter employee_id: "))
    ename=input("employee_name: ")
    edept=input("employee_department: ")
    esal=int(input("salary: "))
    cur.execute("INSERT INTO details (employee_id, employee_name, employee_department, employee_salary, employee_attendance, employee_leaves) VALUES (%s,%s,%s,%s,%s,%s)", (eid, ename, edept, esal, "Not Marked", 0))
    con.commit()
    print("="*80)
    print("--- ADD_EMPLOYEE ---".center(85))
    print("="*80)
    print("inserted successfully")
    con.close()

def Search_employee():
    con=get_con()
    cur=con.cursor()
    sid=int(input("enter employee_id to search: "))
    cur.execute("SELECT * FROM details WHERE employee_id=%s",(sid,))
    r=cur.fetchone()
    print("="*80)
    print("--- SEARCH_EMPLOYEE ---".center(85))
    print("="*80)
    if r:
        print(r)
    else:
        print("not found")
    con.close()

def Update_employee():
    con=get_con()
    cur=con.cursor()
    eid=int(input("enter employee_id to update: "))
    nsal=int(input("new salary: "))
    cur.execute("UPDATE details SET employee_salary=%s WHERE employee_id=%s",(nsal,eid))
    con.commit()
    print("="*80)
    print("--- UPDATE_EMPLOYEE ---".center(85))
    print("="*80)
    print("updated")
    con.close()

def Delete_employee():
    con=get_con()
    cur=con.cursor()
    eid=int(input("enter employee_id to delete: "))
    cur.execute("DELETE FROM details WHERE employee_id=%s",(eid,))
    con.commit()
    print("="*80)
    print("--- DELETE_EMPLOYEE ---".center(85))
    print("="*80)
    print("deleted")
    con.close()

def Salary_Calculation():
    con=get_con()
    cur=con.cursor()
    cur.execute("SELECT SUM(employee_salary) FROM details")
    total=cur.fetchone()[0]
    print("="*80)
    print("--- SALARY_CALCULATION ---".center(85))
    print("="*80)
    print("Total Salary:", total)
    con.close()

def Department_Management():
    con=get_con()
    cur=con.cursor()
    cur.execute("SELECT * FROM details")
    print("="*80)
    print("--- DEPARTMENT_MANAGEMENT ---".center(85))
    print("="*80)
    for r in cur.fetchall():
        print(r)
    con.close()


def Employee_performance():
    con=get_con()
    cur=con.cursor()
    cur.execute("SELECT employee_id, employee_name, employee_salary FROM details")
    rows = cur.fetchall()
    if not rows:
        print("No employees found!")
        con.close()
        return

    print("="*80)
    print("--- EMPLOYEE_PERFORMANCE REPORT ---".center(85))
    print("="*80)

    salaries = [r[2] for r in rows]
    total_emp = len(rows)
    avg_sal = sum(salaries) / total_emp
    max_sal = max(salaries)
    min_sal = min(salaries)

    print(f"Total Employees : {total_emp}")
    print(f"Average Salary : {avg_sal:.2f}")
    print(f"Highest Salary : {max_sal}")
    print(f"Lowest Salary : {min_sal}")
    print("-"*80)

    for eid, ename, esal in rows:
        if esal == max_sal:
            status = "Top Earner!"
        elif esal >= avg_sal:
            status = "Above Average"
        else:
            status = "Below Average"
        print(f"ID: {eid} | Name: {ename} | Salary: {esal} | Status: {status}")

    con.close()

def Branches():
        import matplotlib.pyplot as plt
        branch_names = ['Chennai', 'Coimbatore', 'Madurai', 'Banglore']
        emp_count = [55, 35, 30, 40]
        colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#9B59B6']

        plt.figure(figsize=(5,6))
        plt.bar(branch_names, emp_count, color=colors, edgecolor='black')
        plt.title('Branch Wise Employee Count', fontsize=14, fontweight='bold')
        plt.xlabel('Branch')
        plt.ylabel('No. of Employees')
        plt.show(block=True)
        print("="*80)
        print("--- EMPLOYEE PERFORMANCE REPORT ---".center(85))
        print("="*80)
        print("Branches: Chennai(25), Coimbatore(15), Madurai(11), Banglore(12)")

def Mark_Attendance():
    con=get_con()
    cur=con.cursor()
    eid=int(input("enter employee_id: "))
    s=input("Present/Absent?: ").upper()
    status = "Present" if s=="P" else "Absent"
    
    # 1. attendance table la history save aagum
    cur.execute("INSERT INTO attendance VALUES(%s, CURDATE(), %s)",(eid, status))
    
    # 2. details table layum update aagum (nee kekradhu idhu dhaan)
    cur.execute("UPDATE details SET employee_attendance=%s WHERE employee_id=%s",(status, eid))
    
    con.commit()
    print("Attendance mark inserted! updated in details")
    con.close()

def Apply_Leave():
    con=get_con()
    cur=con.cursor()
    eid=int(input("enter employee_id: "))
    ldate=input("leave date (YYYY-MM-DD): ")
    reason=input("reason for the leave: ")
    cur.execute("INSERT INTO leaves(emp_id, leave_date, reason) VALUES(%s,%s,%s)",(eid, ldate, reason))
    cur.execute("UPDATE details SET employee_leaves = IFNULL(employee_leaves,0) + 1 WHERE employee_id=%s",(eid,))
    con.commit()
    print("Leave apply inserted! updated in details")
    con.close()
    
import mysql.connector

conn = mysql.connector.connect(host="localhost", user="root", password="YOUR_PASSWORD", database="employee")
cursor = conn.cursor()

def login():
    print("\n--- LOGIN ---")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    cursor.execute("SELECT role FROM users WHERE username=%s AND password=%s", (username, password))
    result = cursor.fetchone()

    if result:
        role = result[0]
        print(f"Login Successful! Welcome {username} ({role})")
        return role
    else:
        print("Invalid Username or Password!")
        return None
user_role = login()
if user_role is None:
    exit()
    
while True:
    print("--- MENU ---".center(85))
    print("1. Add employee")
    print("2. Search employee")
    print("3. Update employee")
    print("4. Delete employee")
    print("5. Salary Calculation")
    print("6. Department Management")
    print("7. Employee Performance")
    print("8. Branches")
    print("9. Mark Attendance")
    print("10.Apply Leave")
    print("11.Exit")
    c=input("Enter your choice: ").strip()
    if c=="1":
        if user_role != 'admin':
            print("Access Denied! Only Admin can ADD Employee")
        else:
            Add_employee()
    elif c=="2":
        Search_employee()
    elif c=="3":
        Update_employee()
    elif c=="4":
        if user_role != 'admin':
            print("Access Denied! Only Admin can Delete Employee")
        else:
            Delete_employee() 
    elif c=="5":
        Salary_Calculation()
    elif c=="6":
        Department_Management()
    elif c=="7":
        Employee_performance()
    elif c=="8":
        Branches()
    elif c=="9":
        Mark_Attendance()
    elif c=="10":
            Apply_Leave()
    elif c=="11":
        print("THANK YOU")
        break
    else:
        print("Please enter 1-11 only")

