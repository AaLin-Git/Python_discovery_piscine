#!/bin/bash python3
import sys
import re
size = len(sys.argv)
if (size != 2):
	print("none")
else:
	key = "z"
	string = sys.argv[1]
	i = re.findall(key, string)
	if (i):
		length = len(i)
		for i in range(length):
			print("z", end='')
		print()
	else:
		print("none")
