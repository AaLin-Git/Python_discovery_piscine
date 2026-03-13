#!/bin/bash python3
num = float(input("Give me a number: "))
if (num - round(num) == 0.0):
	print("This number is an integer.")
else:
	print("This number is a decimal.")
