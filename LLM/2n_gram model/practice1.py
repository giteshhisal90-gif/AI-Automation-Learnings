text = """
After the king had been crowned, he loved his people dearly. The king was known for his wisdom and kindness. After loved by all, the king ruled the kingdom with fairness and justice. The people celebrated the king's reign with festivals and feasts. After the celebrations, the king would often walk among his subjects, listening to their concerns and offering guidance. The king's love for his people was evident in every decision he made, ensuring that the kingdom thrived under his rule. After many years of prosperity, the king's legacy lived on, remembered fondly by generations to come.
"""

words = text.lower().split()

def Build_ngram_model(words,n=2):
  counts = {}

  for i in range(len(words)-n+1):
    context = tuple(words[i:i+n-1])
    target = words[i+n-1]

    if context not in counts:
      counts[context] = {}

    if target not in counts[context]:
      counts[context][target] = 0

    counts[context][target] += 1

  probs = {}

  for context in counts:
    total = sum(counts[context].values())
    probs[context]={}
    for target in counts[context]:
      probs[context][target] = counts[context][target]/total

  return probs


bigram = Build_ngram_model(words,2)
trigram = Build_ngram_model(words,3)
qutragram = Build_ngram_model(words,4)


import random

def generate_ngram(model,n,start_word,num_words=25):
  output = list(start_word)

  for _ in range(num_words):
    context=tuple(output[-(n-1):])
    if context not in model:
      break

    options = list(model[context].keys())
    probs =  list(model[context].values())

    next_word = random.choices(options,weights=probs,k=1)[0]

    output.append(next_word)

  return " ".join(output)

print("\n-----Bigram model------\n")

for i in range(3):
  print(f"{generate_ngram(bigram,2,['the'])}")


print("\n\n----trigram model-----\n")

for i in range(3):
  print(f"{generate_ngram(trigram,3,['the','king'])}")


print("\n\n-------Qutragram model-------\n")

for i in range(3):
  print(f"{generate_ngram(qutragram,4,['the','king','was'])}")

