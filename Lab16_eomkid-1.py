"""
Program Name: Ohio Unemployment Rate Visualizer
Author: Brandon Barrett
Purpose: A program to graphically visualize the unemployment
rate in Ohio from 1976 - 2022
Date: December 6, 2026
"""
import matplotlib.pyplot as plt
import csv
import datetime

dates_col = None
rates_col = None

with open("OHUR.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    for index, name in enumerate(header):
        if name == "DATE":
            dates_col = index
        if name == "OHUR":
            rates_col = index
    dates = []
    rates = []
    for row in reader:
        try:
            dates.append(datetime.datetime.strptime(
                row[dates_col], "%Y-%m-%d"))  # type:ignore
            rates.append(float(row[rates_col]))  # type:ignore
        except ValueError:
            print("There was an error in parsing the data")
            continue
plt.plot(dates, rates)
plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Dates")
plt.ylabel("Unemployment Rate")
plt.savefig("Ohio Unemployment from 1976 - 2022.png")
plt.show()
