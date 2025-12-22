import openpyxl


def get_data_from_excel(path, sheet_name):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheet_name]
    data = []

    # Iterating from the second row to skip headers
    for row in sheet.iter_rows(min_row=2, values_only=True):
        data.append(dict(username=row[0], password=row[1]))

    return data