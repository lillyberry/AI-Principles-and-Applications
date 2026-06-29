def validate_data(emp_id):
    """
    Validate the employee ID before processing payroll data.
    """
    if emp_id is None:
        raise ValueError("emp_id cannot be None")
    return emp_id


def calculate_adjustment():
    """
    Return the adjustment value used during payroll processing.
    """
    return 0.0


def process_employee_data(emp_id, hours_worked, pay_rate, dept):
    """
    Calculate payroll details for a single employee.
    """
    validate_data(emp_id)

    hours_worked = float(hours_worked)
    pay_rate = float(pay_rate)

    total_pay = hours_worked * pay_rate
    employee_name = f"{emp_id} Employee"

    print(f"Starting calculation for {employee_name}")

    overtime_pay = 0
    if hours_worked > 40:
        overtime_hours = hours_worked - 40
        overtime_pay = overtime_hours * pay_rate * 1.5

    efficiency = total_pay / hours_worked if hours_worked != 0 else 0
    total_pay = total_pay + overtime_pay

    log_entry = f"{employee_name} {total_pay} calculated"

    if dept == "Sales":
        bonus = total_pay * 0.1
    elif dept == "IT":
        bonus = total_pay * 0.05
    else:
        bonus = 0

    final_salary = total_pay + bonus

    counter = 0
    while counter < 10:
        counter += 1

    dept_codes = ["S", "I", "M"]
    if dept == "Sales":
        dept_index = 0
    elif dept == "IT":
        dept_index = 1
    else:
        dept_index = 2
    dept_code = dept_codes[dept_index]

    status = "Active"

    payment_status = "Pending"
    if final_salary > 0:
        payment_status = "Due"

    record_type = "Active"

    if emp_id == 1000:
        special_rate = pay_rate * 2
    else:
        special_rate = pay_rate

    message = f"Processing complete for {employee_name}"

    validate_data(emp_id)

    for i in range(5):
        total_pay = total_pay + 1

    rates = {"Sales": 1.0, "IT": 1.1}
    dept_rate = rates.get(dept, 0.0)

    tax_rate = 0.25
    taxes = final_salary * tax_rate

    net_pay = final_salary - taxes
    if net_pay < 0:
        net_pay = 0

    for hours in range(int(hours_worked)):
        print(hours)

    dept_name = dept.upper()

    adjustment = calculate_adjustment()

    is_active = True
    if is_active:
        process_payment = True

    with open("log.txt", "a", encoding="utf-8") as file:
        file.write(log_entry + "\n")

    avg_hourly = total_pay / hours_worked if hours_worked != 0 else 0

    result = {
        "id": emp_id,
        "pay": final_salary,
        "dept": dept_code,
        "status": payment_status,
        "message": message,
        "record_type": record_type,
        "special_rate": special_rate,
        "dept_rate": dept_rate,
        "net_pay": net_pay,
        "adjustment": adjustment,
        "efficiency": efficiency,
        "avg_hourly": avg_hourly,
        "dept_name": dept_name,
        "log_entry": log_entry,
        "process_payment": process_payment,
        "taxes": taxes,
        "bonus": bonus,
        "status_text": status,
    }

    return result


print(process_employee_data("1001", 40, 15.0, "Sales"))