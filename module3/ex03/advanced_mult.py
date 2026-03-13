#!/bin/bash python3
i = 0
while (i <= 10):
	j = 0
	print("Table of " + str(i) + ": ", end='')
	while (j <= 10):
		res = i * j
		print (res, end=' ')
		j += 1
	print()
	i += 1