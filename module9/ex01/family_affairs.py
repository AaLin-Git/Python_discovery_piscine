#!/bin/bash python3

def find_the_redheads(dict):
	redheads = filter(lambda key: dict[key] == "red", dict)
	return list(redheads)
	# arr = []
	# for i in dict:
	# 	if dict[i] == "red":
	# 		arr.append(i)
	# new_list = list(arr)
	# return new_list
	

dupont_family = {
"florian": "red",
"marie": "blond",
"virginie": "brunette",
"david": "red",
"franck": "red"
}

print(find_the_redheads(dupont_family))
