#!/bin/bash python3
import sys
size = len(sys.argv)
if (size > 1):
	print(sys.argv[1])
else:
	print("none")