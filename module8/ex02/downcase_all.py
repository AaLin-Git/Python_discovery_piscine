#!/bin/bash python3
import sys

def downcase_it(msg):
	return msg.lower()

size = len(sys.argv)
if (size < 2):
	print("none")
else:
	for i in sys.argv:
		if i == sys.argv[0]:
			continue
		print(downcase_it(i))
