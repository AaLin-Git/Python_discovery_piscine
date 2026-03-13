#!/bin/bash python3
import sys

def shrink(msg):
	print(msg[0:8])

def enlarge(msg):
	z_msg = "ZZZZZZZZ"
	new_msg = msg + z_msg
	print(new_msg[0:8])

size = len(sys.argv)
if (size < 2):
	print("none")
else:
	for i in sys.argv:
		if i == sys.argv[0]:
			continue
		length = len(i)
		if (length == 8):
			print(i)
		elif (length > 8):
			shrink(i)
		else:
			enlarge(i)
