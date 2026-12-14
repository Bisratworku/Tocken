import numpy as np


def readfile(path:str, batch):
	para = ""
	with open(path, 'r',encoding = "utf8") as f:
		line = f.readlines()
		for  idx,i in enumerate(line):
			if idx == batch:
				break
			else:
				para +=i.strip()
	return para
text = readfile("shakespeare.txt", 300).encode("utf-8")
tocken = list(map(int, text))
t = tocken
pair_tocken = [i for i in zip(tocken, tocken[1:]) ]

def count(tocken : list):
	count = {}
	for i in zip(tocken, tocken[1:]):
		count[i] = count.get(i, 0) + 1
	return sorted([[v,k] for k,v in count.items()], reverse = True)
sort_values = count(tocken)
#input [1,2,3,4,5,6,7,8,9] change pair (8,9) to 100 the output should be [1,2,3,4,5,6,7,100]


def merge(tocken:list, pair : tuple, new_tocken: int):
	i = 0
	arr = []
	while i < len(tocken) :
		if i < len(tocken) -1 and tocken[i] == pair[0] and tocken[i + 1] == pair[1]:
			arr.append(new_tocken)
			i += 2
		else:
			arr.append(tocken[i])
			i += 1
	return arr
	