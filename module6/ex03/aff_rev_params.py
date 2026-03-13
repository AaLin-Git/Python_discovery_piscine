#!/bin/bash python3
import sys
size = len(sys.argv)
if (size < 3):
	print("none")
else:
	while (size > 1):
		print(sys.argv[size - 1])
		size -= 1
	