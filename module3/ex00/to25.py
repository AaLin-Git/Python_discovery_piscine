#!/bin/bash python3
print("Enter a number less than 25")
num = input()
num = int(num)
if num > 25:
	print("Error")
else:
	while (num < 26):
		print("Inside the loop, my variable is " + str(num))
		num += 1