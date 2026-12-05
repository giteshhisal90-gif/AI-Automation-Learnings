import random
corpus = """
the king sat on the throne in the royal palace
the queen sat beside the king on the throne
the king wore a golden crown on his head
the queen wore a beautiful silver crown
the king ruled the kingdom with great wisdom
the queen ruled the kingdom with great kindness
the king loved playing cricket in the garden
the queen loved playing chess in the palace
the prince trained with the royal knight every morning
the princess studied with the wise teacher every evening
the knight protected the king and the queen
the teacher advised the king and queen wisely
the kingdom had a beautiful garden and a large palace
the people loved the king and queen very much
the crown was the symbol of the royal kingdom
the king walked through the garden every evening
the queen enjoyed reading books in the palace
the prince loved riding horses in the garden
the princess loved painting beautiful pictures
the king and queen lived happily in the royal palace
"""

words = corpus.lower().split()

vocab = sorted(set(words))
vocab_size = len(vocab)

# dictionary for quick access
word_to_index = {word:idx for idx,word in enumerate(vocab)}
idx_to_word = {idx : word for idx,word in enumerate(vocab)}

WINDOWS_SIZE = 2

def create_training_pairs(words, window_size):
   pairs = []

   for center_pos in range(len(words)):
      center_idx = word_to_index[words[center_pos]]
      window_start = max(0,center_pos-window_size)
      window_end = min(len(words),center_pos+window_size + 1)

      for  neighbor_pos in range(window_start,window_end):
         if neighbor_pos != center_pos:
            neighbor_idx = word_to_index[words[neighbor_pos]]
            pairs.append((center_idx, neighbor_idx))

   return pairs

training_pairs = create_training_pairs(words, WINDOWS_SIZE)
# print(training_pairs[:10])  # Print first 10 training pairs for verification

# for center_idx , neighbor_idx in training_pairs[:15]:
#    center_word = idx_to_word[center_idx]
#    neighbor_word = idx_to_word[neighbor_idx]
#    print(f"{center_word} -> {neighbor_word}")
import numpy as np

EMBEDING_DIM = 30

np.random.seed(42)
vector = np.random.randn(vocab_size, EMBEDING_DIM)*0.1

def cosine_similarity(word1,word2):
   v1 = vector[word_to_index[word1]]
   v2 = vector[word_to_index[word2]]
   dot = np.dot(v1,v2)


   norml1 = np.linalg.norm(v1)
   norml2 = np.linalg.norm(v2)

   if norml1 == 0 or norml2 == 0:
      return 0.0

   return dot/(norml1*norml2)

LEARNING_RATE = 0.05
NUM_EPOCHS = 80
NUM_NEGATIVES = 5

def sigmoid(x):
   x = np.clip(x,-10,10)
   return 1/(1+np.exp(-x))

# print(f"{sigmoid(-5):.4f}")


# Training Loop

print("="*50)
print("Training started")
print("="*50)

for epoch in range(NUM_EPOCHS):
   total_loss = 0

   random.shuffle(training_pairs)
   for center_idx, neighbor_idx in training_pairs:
      center_vec = vector[center_idx]
      neighbor_vec = vector[neighbor_idx]

      similarity = np.dot(center_vec, neighbor_vec)

      confidence = sigmoid(similarity)

      error = confidence - 1

      total_loss += -np.log(confidence + 1e-10)

      vector[center_idx] -= LEARNING_RATE * error * neighbor_vec
      vector[neighbor_idx] -= LEARNING_RATE * error * center_vec

   # Negative Sampling
   for _ in range(NUM_NEGATIVES):
      ned_idx = random.randint(0,vocab_size-1)
      neg_vec = vector[ned_idx]

      neg_similirity = np.dot(center_vec , neg_vec)
      neg_confidence = sigmoid(neg_similirity)

      neg_error = neg_confidence

      total_loss += -np.log(1-neg_confidence + 1e-10)
      vector[center_idx] -= LEARNING_RATE * neg_error * neg_vec
      vector[ned_idx] -= LEARNING_RATE * neg_error * center_vec

   if (epoch+1) % 10 == 0:
      avg_loss = total_loss / len(training_pairs)

      sim_kq = cosine_similarity("king","queen")
      sim_kc = cosine_similarity("king","crown")

      print(f"\n Epoch {epoch+1}/{NUM_EPOCHS} - Average Loss: {avg_loss:.4f}")
      print(f"Similarity between 'king' and 'queen': {sim_kq:.4f}")
      print(f"Similarity between 'king' and 'crown': {sim_kc:.4f}")

