text = """
  king henry loved the queen and the queen loved the king. The king was happy and the queen was happy. The king and the queen lived happily ever after.They loved playing chess and cricket in the garden. The king and queen walked in the garden. The king loved the kingdom and the people loved the king.
  The king loved playing cricket in the garden. The queen loved playing chess in the palace.
"""

print(text)
words = text.lower().split()
# print(words)

pair_counts = {}
for i in range(len(words)-1):
  current_word = words[i]
  next_word = words[i+1]

  if current_word not in pair_counts:
    pair_counts[current_word] = {}

  if next_word not in pair_counts[current_word]:
    pair_counts[current_word][next_word]=0

  pair_counts[current_word][next_word] += 1


# print(f"After the : {pair_counts['the']}")
# print(f"After loved : {pair_counts['loved']}")


pair_probs = {}
for current_word in pair_counts:
  pair_probs[current_word] = {}
  total = sum(pair_counts[current_word].values())

  for next_word in pair_counts[current_word]:
    pair_probs[current_word][next_word] = pair_counts[current_word][next_word]/total


print("\nProbabilities of After the : ")
for word,prob in sorted(pair_probs['the'].items(),key = lambda x:-x[1]):
  print(f"{word}:{prob:.1%}")


import random
def generate_token(start_word,num_word=20):
  current_word = start_word
  output = [current_word]

  for _ in range(num_word):
    if current_word not in pair_probs:
      break;

    options = list(pair_probs[current_word].keys())
    probabilities = list(pair_probs[current_word].values())

    next_word = random.choices(options,weights=probabilities,k=1)[0]


    output.append(next_word)
    current_word = next_word

  return " ".join(output)


print("\nGenerated text : ")

for i in range(10):
  print(f"{i+1}. {generate_token('the', 20)}")