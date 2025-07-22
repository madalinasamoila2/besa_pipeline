# DO NOT USE

# import pandas as pd
# import hashlib

# # === 1. LOAD DATA ===
# clients_projects = pd.read_excel('raw_clients_projects.xlsx')
# services_invoices = pd.read_excel('raw_services_invoices.xlsx')
# expenses = pd.read_excel('raw_expenses.xlsx')
# worklog = pd.read_excel('raw_employees_worklog.xlsx')
# employees = pd.read_excel('raw_employees.xlsx')

# # === 2. CLIENT TABLE ===
# clients = clients_projects[['client_name', 'client_address', 'client_email_address', 'client_phone_number', 'client_acquisition_source']].drop_duplicates().copy()
# clients = clients.reset_index(drop=True)
# clients['client_numeric_id'] = clients.index + 1
# clients['client_id'] = clients['client_numeric_id'].apply(lambda x: f"C{x:03d}")
# client_df = clients[['client_id', 'client_name', 'client_address', 'client_email_address', 'client_phone_number']].copy()

# # === 3. PROJECT TABLE ===
# projects = clients_projects[['work_session_id', 'project_name', 'start_date', 'end_date', 'project_status', 'client_name']].copy()
# projects = projects.merge(clients[['client_name', 'client_id']], on='client_name', how='left')
# projects['project_number'] = projects.groupby('client_id').cumcount() + 1
# projects['project_id'] = projects.apply(lambda row: f"{row['client_id']}-{row['project_number']}", axis=1)
# project_df = projects[['project_id', 'project_name', 'start_date', 'end_date', 'project_status', 'client_id']].copy()

# # === 4. SERVICE TABLE ===
# services = services_invoices.copy()
# services = services.merge(projects[['work_session_id', 'project_name', 'client_name', 'project_id']], on=['work_session_id', 'project_name', 'client_name'], how='left')
# services['service_number'] = services.groupby('project_id').cumcount() + 1
# services['service_id'] = services['project_id'] + '-' + services['service_number'].astype(str)
# services['service_name'] = services['service_description'].str.extract(r'^([\w\s]+)')
# service_df = services[['service_id', 'service_name', 'service_description', 'service_price', 'project_id']].copy()

# # === 5. INVOICE TABLE ===
# invoices = services.groupby(['project_id', 'work_session_id']).sum(numeric_only=True).reset_index()
# invoices['invoice_id'] = invoices.apply(lambda row: hashlib.md5((str(row.project_id) + str(row.work_session_id)).encode()).hexdigest()[:8], axis=1)
# invoice_df = invoices[['invoice_id', 'service_price', 'project_id']].rename(columns={'service_price': 'invoice_total'}).copy()

# # === 6. EXPENSE TABLE ===
# expenses = expenses.merge(projects[['work_session_id', 'project_id']], on='work_session_id', how='left')
# expenses['expense_id'] = expenses.apply(lambda x: hashlib.md5((x['expense_name'] + str(x['expense_cost'])).encode()).hexdigest()[:8], axis=1)
# expenses_df = expenses[['expense_id', 'expense_name', 'quantity', 'expense_cost', 'project_id']].copy()

# # === 7. EMPLOYEE TABLE ===
# employees['employee_id'] = range(1, len(employees) + 1)
# employee_df = employees[['employee_id', 'employee_name', 'employee_cost_per_labor']].copy()

# # === 8. EMPLOYEEWORKLOG TABLE ===
# worklog = worklog.merge(employees[['employee_name', 'employee_cost_per_labor', 'employee_id']], on='employee_name', how='left')
# worklog = worklog.merge(projects[['work_session_id', 'project_id']], on='work_session_id', how='left')
# worklog['total_labor_cost'] = worklog['days_worked'] * worklog['employee_cost_per_labor']
# worklog['worklog_id'] = worklog.apply(lambda x: hashlib.md5((x['employee_name'] + str(x['project_id']) + str(x['work_session_id'])).encode()).hexdigest()[:8], axis=1)
# employeeworklog_df = worklog[['worklog_id', 'days_worked', 'employee_cost_per_labor', 'total_labor_cost', 'employee_id', 'project_id']].copy()

# # === 9. EXPORT TO CSV ===
# client_df.to_csv('client.csv', index=False)
# project_df.to_csv('project.csv', index=False)
# service_df.to_csv('service.csv', index=False)
# invoice_df.to_csv('invoice.csv', index=False)
# expenses_df.to_csv('expense.csv', index=False)
# employee_df.to_csv('employee.csv', index=False)
# employeeworklog_df.to_csv('employeeworklog.csv', index=False)

# print("✅ All tables exported as CSV files.")
