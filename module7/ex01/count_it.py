#!/bin/bash python3
import sys
size = len(sys.argv)
if (size < 2):
	print("none")
else:
	print(f"parameters: {size - 1}")
	i = 1
	for i in sys.argv[1:]:
		length = len(i)
		print(f"{i}: {length}")
