#!/bin/bash python3
arr = [2, 8, 9, 48, 8, 22, -12, 2]
new_arr = []
for num in arr:
	new_arr += [num + 2]
print(f"Original array: {arr}")
print(f"New array:  {new_arr}")