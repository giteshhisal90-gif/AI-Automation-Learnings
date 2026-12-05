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