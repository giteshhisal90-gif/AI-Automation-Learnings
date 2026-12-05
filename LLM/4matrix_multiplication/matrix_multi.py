import numpy as np

cricketeers = np.array([
[8,5,7,9],
[9,3,7,8],
[2,10,6,7],
[8,2,6,7]
])

ideal_captan = np.array([8,5,7,9])

names = ["Virat",'Bhumbra',"Rohit"]

print("one at a time (loop): ")


for i,name in enumerate(names):
  score =0
  for j in range(4):
    score += cricketeers[i][j] * ideal_captan[j]

  print(f" {name}:{score}")


print("\n all at once (matrix): ")

all_scores =  cricketeers @ ideal_captan

for name,score in zip(names,all_scores):
  print(f"{name}: {score}")

  