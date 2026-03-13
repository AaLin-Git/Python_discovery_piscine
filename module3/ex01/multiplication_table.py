#!/bin/bash python3
print("Enter a number")
num = input()
num = int(num)
i = 0
while (i < 10):
	res = i * num
	print(str(i) + " x " + str(num) + " = " + str(res))
	i += 1