virat = [9,3,7,8]
bumbra = [2,10,6,9]
rohit = [8,2,6,7]


def dot_product(vec_a,vec_b):
  total = 0
  for i in range(len(vec_a)):
    total += vec_a[i]*vec_b[i]
  return total


rajat = [9,8,7,9]
rahul = [90,80,70,90]

# print(dot_product(rajat,rahul))

# cosin_similarity = dot_product(a,b)/(mag(a)*mag(b))

import math

def vector_size(vec):
  total = 0
  for x in vec:
    total += x*x
  return math.sqrt(total)

# print(f"The size of vector : {vector_size(virat)}")


def cosin_similarity(vec_a,vec_b):
  dot = dot_product(vec_a,vec_b)
  size_a = vector_size(vec_a)
  size_b = vector_size(vec_b)


  if size_a==0 or size_b == 0 :
    return 0

  return dot/(size_a*size_b)

# print(cosin_similarity(rajat,rahul))
# print(cosin_similarity(rajat,rajat))


king = [0.8,0.6,-0.3,0.9,0.2]
queen = [0.7,0.7,-0.2,0.8,0.3]
cricket = [-0.1,0.2,0.1,-0.6,-0.2]
potato = [-0.5,-0.3,0.1,-0.6,-0.2]

# print(cosin_similarity(king,queen))

def find_best_word_in_llm(requrement_vec,vocabulary):
  score = {}
  for word_name,word_vector in vocabulary.items():
    score[word_name]=cosin_similarity(requrement_vec,word_vector)

  return sorted(score.items(),key=lambda x:-x[1])

vocab = {"king":king,"queen":queen,"cricket":cricket,"potato":potato}
requrment = [0.75,0.65,-0.25,0.85,0.25]

for word,score in find_best_word_in_llm(requrment,vocab):
  print(f"  {word} : {score:.3f}")






