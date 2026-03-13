#!/bin/bash python3
import sys
size = len(sys.argv)
if (size == 2):
	str = sys.argv[1]
	for i in str:
		print(i.upper(), end='')
	print()
else:
	print("none")