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

with open("OHUR.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    for index, name in enumerate(header):
        print(index, name)
