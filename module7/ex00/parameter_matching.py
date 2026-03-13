#!/bin/bash python3
import sys
size = len(sys.argv)
if (size != 2):
	print("none")
else:
	key = sys.argv[1]
	param = input("What was the parameter? ")
	if (param == key):
		print("Good job!")
	else:
		print("Nope, sorry...")