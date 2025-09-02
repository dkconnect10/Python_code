import csv

path = '/home/dilipkumar/Documents/Study_repo/python_code/file_system/problem_01/employees_problem.csv'
cleaned_path = '/home/dilipkumar/Documents/Study_repo/python_code/file_system/problem_01/employees_cleaned.csv'

def read_csv(path):
    if not path:
        return "File Not found"
    print("file found successfully")
    
    empty_row = []
    empty_Column = []
    cleaning_data = []
    
    with open(path, 'r') as file:
        excel = csv.reader(file)
    
        for index, row in enumerate(excel):
            if not any(row):
                print("enterd")
                continue

            for Column_index, Column in enumerate(row):
                if Column == "": 
                    print("Hear it is")
                    empty_Column.append(f"Row {index}, Column {Column_index} is empty")         
            cleaning_data.append(row)
    print("empty_row:", empty_row)  
    print("empty_column:", empty_Column) 
    
    
    # Ye block ek hi indent pe hona chahiye
    with open(cleaned_path, 'w', newline="") as output: 
        writing_file = csv.writer(output)
        writing_file.writerows(cleaning_data)

read_csv(path)
