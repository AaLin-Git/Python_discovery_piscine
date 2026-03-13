#!/bin/bash python3
import sys
import re
size = len(sys.argv)
if (size < 2):
	print("none")
else:
	for word in sys.argv:
		if word == sys.argv[0]:
			continue
		end = len(word)
		start = end - 3
		x = word.find("ism", start, end)
		if (x == -1):
			print(f"{word}ism")
		else:
			continue
