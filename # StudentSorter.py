# SortsTestHarness.py

import numpy as np
import DSAsorts
import sys

def usage():
    print("Usage: python3 SortsTestHarness.py input_file.csv b|s|i")
    print("       where")
    print("       input_file.csv is the CSV file to sort")
    print("       b is for bubblesort")
    print("       s is for selection sort")
    print("       i is for insertion sort")

def sort_student_data(file_path, sort_algorithm):
    student_data = np.genfromtxt(file_path, delimiter=',', dtype=None)

    if sort_algorithm == "b":
        DSAsorts.bubbleSort(student_data, compare_func=lambda x, y: x[0] < y[0])  # Assuming student IDs are in the first column
    elif sort_algorithm == "s":
        DSAsorts.selectionSort(student_data, compare_func=lambda x, y: x[0] < y[0])
    elif sort_algorithm == "i":
        DSAsorts.insertionSort(student_data, compare_func=lambda x, y: x[0] < y[0])
    else:
        print("Unsupported sort algorithm")
        return

    sorted_file_path = f"sorted_{sort_algorithm}_{file_path}"
    np.savetxt(sorted_file_path, student_data, delimiter=',', fmt='%s')  # Save sorted data to a new file

    print(f"Sorted data saved to: {sorted_file_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        usage()
    else:
        input_file = sys.argv[1]
        sort_algorithm = sys.argv[2]

        sort_student_data(input_file, sort_algorithm)
