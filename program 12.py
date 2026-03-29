import csv

# open the csv file
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    
    row_count = 0
    for row in reader:
        row_count += 1

print("Total number of rows in the CSV file:", row_count)