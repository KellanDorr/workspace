import csv

FILENAME = "Studio9_Sample_Input.csv"

def read_data(filename):
    # Read data from the CSV file.
    with open(filename, "r") as file:
        reader = csv.reader(file)

        return list(reader)
    

        

def write_data(filename):
    # Write data to a CSV file.
    with open(filename, "w", newline = "") as file:
        writer = csv.writer(file)
    
    # Notify user of successful write operation.
    print("CSV file written successfully!\n")

def append_data(filename):
    # Open CSV file to append a machine data record.
    with open(filename, "a", newline = "") as file:
        writer = csv.writer(file)

        writer.writerow


def get_data(filename):
# need to read from the file the 5 moi data, goal average, standard deviation. Read those individually and than add MOi data to list goal average to varibale, sd to variable
    moi_data = []
    data = read_data(filename)
    
    for row in data:
        for item in row:
            moi_data.append(item)
    
    return moi_data
        
data_tup = get_data(FILENAME)
print(data_tup)