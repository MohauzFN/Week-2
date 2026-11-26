from random import * 

output=[] 
list = ["Adam A","Ben B","Cam C","Dean D"] 
shuffle(list) 

print(list) 

for i in range(0,len(list)): 
	output.append(list[i].lstrip().split(" ")[0])
	if len(output)==1:
		print(f"{output}")
	else:
		print(f"{', '.join(output[:-1])} and {output[-1]}.")
