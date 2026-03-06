from datetime import datetime


def create_users():
    print("Create users, passwords, and roles")
    with open("Users.txt", "a", encoding="utf-8") as user_file:
        while True:
            username = input("Enter a username or 'End' to quit: ")
            if username.upper() == "END":
                break

            userpwd = input("Enter password: ")
            userrole = get_user_role()
            user_file.write(f"{username}|{userpwd}|{userrole}\n")

    print_user_info()


def get_user_role():
    while True:
        userrole = input("Enter a role (Admin or User): ")
        if userrole.upper() in ["ADMIN", "USER"]:
            return userrole
        print("Invalid role. Enter Admin or User.")


def print_user_info():
    try:
        with open("Users.txt", "r", encoding="utf-8") as user_file:
            for line in user_file:
                username, userpassword, userrole = line.strip().split("|")
                print("User Name:", username, "Password:", userpassword, "Role:", userrole)
    except FileNotFoundError:
        print("No users found.")


def login():
    username = input("Enter username: ")
    userpwd = input("Enter password: ")

    try:
        with open("Users.txt", "r", encoding="utf-8") as user_file:
            for line in user_file:
                saved_user, saved_pwd, saved_role = line.strip().split("|")
                if username == saved_user and userpwd == saved_pwd:
                    return saved_role, username
    except FileNotFoundError:
        pass

    return "None", username


def get_emp_name():
    return input("Enter employee name: ")


def get_dates_worked():
    fromdate = input("Enter a start date (mm/dd/yyyy): ")
    todate = input("Enter the end date (mm/dd/yyyy): ")
    return fromdate, todate


def get_hours_worked():
    return float(input("Enter the amount of hours worked: "))


def get_hourly_rate():
    return float(input("Enter hourly rate: "))


def get_tax_rate():
    taxrate = float(input("Enter tax rate: "))
    return taxrate / 100


def calc_tax_and_net_pay(hours, hourlyrate, taxrate):
    grosspay = hours * hourlyrate
    incometax = grosspay * taxrate
    netpay = grosspay - incometax
    return grosspay, incometax, netpay


def print_info(details_printed):
    tot_employees = 0
    tot_hours = 0.00
    tot_gross_pay = 0.00
    tot_tax = 0.00
    tot_net_pay = 0.00
    emp_totals = {}

    try:
        emp_file = open("Employees.txt", "r", encoding="utf-8")
    except FileNotFoundError:
        print("No employee data found.")
        return

    while True:
        rundate = input("Enter start date for report (mm/dd/yyyy) or All for all data: ")
        if rundate.upper() == "ALL":
            break
        try:
            rundate = datetime.strptime(rundate, "%m/%d/%Y")
            break
        except ValueError:
            print("Invalid date format. Try again.\n")

    with emp_file:
        for line in emp_file:
            emp_list = line.strip().split("|")
            fromdate = emp_list[0]

            if str(rundate).upper() != "ALL":
                checkdate = datetime.strptime(fromdate, "%m/%d/%Y")
                if checkdate < rundate:
                    continue

            todate = emp_list[1]
            empname = emp_list[2]
            hours = float(emp_list[3])
            hourlyrate = float(emp_list[4])
            taxrate = float(emp_list[5])

            grosspay, incometax, netpay = calc_tax_and_net_pay(hours, hourlyrate, taxrate)
            print(fromdate, todate, empname, f"{hours:,.2f}", f"{hourlyrate:,.2f}", f"{grosspay:,.2f}", f"{taxrate:,.1%}", f"{incometax:,.2f}", f"{netpay:,.2f}")

            tot_employees += 1
            tot_hours += hours
            tot_gross_pay += grosspay
            tot_tax += incometax
            tot_net_pay += netpay
            details_printed = True

    emp_totals["TotEmp"] = tot_employees
    emp_totals["TotHrs"] = tot_hours
    emp_totals["TotGrossPay"] = tot_gross_pay
    emp_totals["TotTax"] = tot_tax
    emp_totals["TotNetPay"] = tot_net_pay

    if details_printed:
        print_totals(emp_totals)
    else:
        print("No detailed information to print")


def print_totals(emp_totals):
    print()
    print(f"Total Number of employees: {emp_totals['TotEmp']}")
    print(f"Total Number of hours worked: {emp_totals['TotHrs']:,.2f}")
    print(f"Total gross pay: {emp_totals['TotGrossPay']:,.2f}")
    print(f"Total income tax: {emp_totals['TotTax']:,.2f}")
    print(f"Total net pay: {emp_totals['TotNetPay']:,.2f}")


if __name__ == "__main__":
    create_users()
    print("\nData Entry")

    user_role, user_name = login()
    details_printed = False

    if user_role.upper() == "NONE":
        print(user_name, "is invalid")
    else:
        if user_role.upper() == "ADMIN":
            with open("Employees.txt", "a", encoding="utf-8") as emp_file:
                while True:
                    empname = get_emp_name()
                    if empname.upper() == "END":
                        break

                    fromdate, todate = get_dates_worked()
                    hours = get_hours_worked()
                    hourlyrate = get_hourly_rate()
                    taxrate = get_tax_rate()
                    emp_file.write(f"{fromdate}|{todate}|{empname}|{hours}|{hourlyrate}|{taxrate}\n")

        print_info(details_printed)
