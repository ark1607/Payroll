def get_emp_name():
    return input("Enter employee name (or END to quit): ")


def get_hours_worked():
    return float(input("Enter hours: "))


def get_hourly_rate():
    return float(input("Enter hourly rate: "))


def get_tax_rate():
    tax_rate = float(input("Enter tax rate: "))
    return tax_rate / 100


def calc_tax_and_net_pay(hours, hourly_rate, tax_rate):
    gross_pay = hours * hourly_rate
    income_tax = gross_pay * tax_rate
    net_pay = gross_pay - income_tax
    return gross_pay, income_tax, net_pay


def print_info(emp_name, hours, hourly_rate, gross_pay, tax_rate, income_tax, net_pay):
    print(
        emp_name,
        f"{hours:,.2f}",
        f"{hourly_rate:,.2f}",
        f"{gross_pay:,.2f}",
        f"{tax_rate:,.1%}",
        f"{income_tax:,.2f}",
        f"{net_pay:,.2f}",
    )


def print_totals(total_employees, total_hours, total_gross_pay, total_tax, total_net_pay):
    print(f"\nTotal number of employees: {total_employees}")
    print(f"Total hours: {total_hours:,.2f}")
    print(f"Total gross pay: {total_gross_pay:,.2f}")
    print(f"Total tax: {total_tax:,.2f}")
    print(f"Total net pay: {total_net_pay:,.2f}")


if __name__ == "__main__":
    total_employees = 0
    total_hours = 0.00
    total_gross_pay = 0.00
    total_tax = 0.00
    total_net_pay = 0.00

    while True:
        emp_name = get_emp_name()
        if emp_name.upper() == "END":
            break

        hours = get_hours_worked()
        hourly_rate = get_hourly_rate()
        tax_rate = get_tax_rate()
        gross_pay, income_tax, net_pay = calc_tax_and_net_pay(hours, hourly_rate, tax_rate)

        print_info(emp_name, hours, hourly_rate, gross_pay, tax_rate, income_tax, net_pay)

        total_employees += 1
        total_hours += hours
        total_gross_pay += gross_pay
        total_tax += income_tax
        total_net_pay += net_pay

    print_totals(total_employees, total_hours, total_gross_pay, total_tax, total_net_pay)
