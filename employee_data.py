import pandas as pd
def load_employee_data(file_path):
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError:
        print("File not found. Starting with empty data.")
        return pd.DataFrame(columns=[
            "Employee_ID",
            "Name",
            "Department",
            "Performance_Rating",
            "Salary"
        ])
def add_employee(df, employee_id, name, department, performance_rating, salary):
    new_employee = pd.DataFrame({
        "Employee_ID": [employee_id],
        "Name": [name],
        "Department": [department],
        "Performance_Rating": [performance_rating],
        "Salary": [salary]})
    df = pd.concat([df, new_employee], ignore_index=True)
    print(f"Employee {name} added successfully.")
    return df
def calculate_average_salary(df):
    return df["Salary"].mean()
def sort_employees_by_performance(df):
    return df.sort_values(by="Performance_Rating", ascending=False)
def save_to_csv(df, file_path):
    df.to_csv(file_path, index=False)
    print("Data saved to", file_path)
def main():
    file_path = "employee_data.csv"
    employee_data = load_employee_data(file_path)
    print("===== Employee Data Management System =====")
    employee_data = add_employee(employee_data, 104, "Ravi Kumar", "Finance", 4.6, 65000)
    employee_data = add_employee(employee_data, 105, "Sneha Rao", "IT", 4.1, 72000)
    avg_salary = calculate_average_salary(employee_data)
    print(f"\nAverage Salary = {avg_salary:.2f}")
    sorted_employees = sort_employees_by_performance(employee_data)
    print("\nEmployees Sorted By Performance:")
    print(sorted_employees[["Name", "Performance_Rating"]])
    save_to_csv(employee_data, file_path)
if __name__ == "__main__":
    main()