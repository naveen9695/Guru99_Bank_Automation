from openpyxl import Workbook
from getpass import getpass

user_id = input("Enter Guru99 User ID: ")
password = getpass("Enter Guru99 Password: ")

workbook = Workbook()
sheet = workbook.active
sheet.title = "Sheet1"

sheet["A1"] = "User ID"
sheet["B1"] = "Password"

sheet["A2"] = user_id
sheet["B2"] = password

workbook.save("testdata/TestData.xlsx")

print("Excel file created successfully")