#!/bin/bash python3
import sys
arr = []
size = len(sys.argv)
if (size != 3):
	print("none")
else:
	a = int(sys.argv[1])
	b = int(sys.argv[2])
	if (a < b):
		for i in range(a, b + 1):
			arr += [i]
		print(arr)
	else:
		print("The first number must be strictly smaller than the second one.")
