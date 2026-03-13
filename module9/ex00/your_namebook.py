#!/bin/bash python3

def array_of_names(dict):
	arr = []
	for i in dict:
		name = i.capitalize() + dict[i].capitalize()
		arr.append(name)
	return arr

persons = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}

print(array_of_names(persons))
