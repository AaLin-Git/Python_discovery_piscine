#!/bin/bash python3
import sys
import re
size = len(sys.argv)
if (size != 3):
	print("none")
else:
	key = sys.argv[1]
	string = sys.argv[2]
	i = re.findall(key, string)
	if (i):
		print(len(i))
	else:
		print("none")
