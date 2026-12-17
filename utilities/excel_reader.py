from pathlib import Path
from openpyxl import load_workbook


class ExcelReader:

    @staticmethod
    def get_credentials():
        file_path = (
            Path(__file__).resolve().parents[1]
            / "testdata" / "TestData.xlsx"
        )

        workbook = load_workbook(file_path)

        sheet = workbook["Sheet1"]

        user_id = sheet["A2"].value
        password = sheet["B2"].value

        workbook.close()

        return user_id, password