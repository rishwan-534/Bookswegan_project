import openpyxl
import os

# Define the path
folder_path = "test_data"
file_path = os.path.join(folder_path, "login_data.xlsx")

# Ensure the directory exists
if not os.path.exists(folder_path):
    os.makedirs(folder_path)

# Create a new workbook and select the active sheet
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Sheet1"

# Add Headers
ws.append(["username", "password"])

# Add Data (Replace these with real valid credentials for Bookswagon)
ws.append(["6383160487", "15ma@1456"])

# Save the file
wb.save(file_path)
print(f"Success! Created valid Excel file at: {file_path}")