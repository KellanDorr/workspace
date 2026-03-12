#######################################################################
# Program Filename: HW3_Kellan_Dorr.py
# Author: Kellan Dorr
# Date: 2026-02-09
# Description: Collects 5 measurements and compares the sample mean to
#              expected bounds computed from a goal mean (mu) and
#              standard deviation (sigma).
# Input: Five positive real measurements, goal average,
#        standard deviation.
# Output: Prints sample mean, bounds, and whether mean is in range.
#######################################################################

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

def append_data(filename, name, score, major):
    # Open CSV file to append a machine data record.
    with open(filename, "a", newline = "") as file:
        writer = csv.writer(file)

        writer.writerow


def get_data(filename):
# need to read from the file the 5 moi data, goal average, standard deviation. Read those individually and than add MOi data to list goal average to varibale, sd to variable
    moi_data = []
    data = read_data(filename)
    for row in data:
        current_row_numbers = []
        for item in row:
            try:
                current_row_numbers.append(float(item))
            except:

                continue
        

        if current_row_numbers:
            moi_data.append(current_row_numbers)
     

    data_vd = True
    while data_vd:
        
        #ask the user for goal average and standard deviation + data validation
        try:
            goal_average = float(input("Please enter the goal average value: "))
            standard_deviation = float(input("Please enter the standard deviation value: "))
            if goal_average > 0 and standard_deviation > 0:
                data_vd = False
            else:
               print("Invalid data in one or both of the variables! Please enter a positive real number only.")     
        except:
            print("Invalid data type! Please enter a positive real number only.")


    return moi_data, goal_average, standard_deviation



def calc_data(data_tup): 
    # unpack data tup, for loop to iterate over each row and column store back in list
    moi_data = data_tup[0]
    goal_average = data_tup[1]
    standard_deviation = data_tup[2]
    average_measurement = []
    lower_bounds = []
    upper_bounds = []

    for row in moi_data:
        average_measurement.append(sum(row) / len(row))
        lower_bounds.append(goal_average - (3 * standard_deviation/((len((row)) ** 0.5))))
        upper_bounds.append(goal_average + (3 * standard_deviation/((len((row)) ** 0.5 ))))

    return average_measurement, lower_bounds, upper_bounds



def data_info(info_tup):
    averages, lowers, uppers = info_tup

    for avg, low, high in zip(averages, lowers, uppers):
        if avg < low:
            msg = "WARNING! The sample average is BELOW the expected range!"
        elif avg > high:
            msg = "WARNING! The sample average is ABOVE the expected range!"
        else:
            msg = "The sample average is within the expected range."
        
        print(f"LB: {low:.4g}, Avg: {avg:.4g}, UB: {high:.4g},{msg}")
    return


def main():

    data_tup = get_data(FILENAME)
    info_tup = calc_data(data_tup)
    data_info(info_tup)


if __name__ == "__main__":
    main()

