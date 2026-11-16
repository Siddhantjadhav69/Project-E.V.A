def calculate_sentence_embedding(embeddings):
    sentence_embedding = []

    for i in range(len(embeddings[0])):
        total = 0

        for j in range(len(embeddings)):
            total += embeddings[j][i]

        average = total / len(embeddings)
        sentence_embedding.append(average)

    return sentence_embedding

def word_embeddings(sentence):

    vocab = {
        "i": 0,
        "love": 1,
        "python": 2
    }

    embedding_matrix = [
        [1, 0],
        [0, 1],
        [1, 1]
    ]

    token_ids = []
    vectors = []


    words = sentence.lower().strip().split()

    for word in words:
        token_ids.append(vocab.get(word))
    print(token_ids)

    for token in token_ids:
        tokens = embedding_matrix[token]
        vectors.append(tokens)
    print(vectors)

    return vectors



def process_sentence(sentence):
    vectors = word_embeddings(sentence)
    result = calculate_sentence_embedding(vectors)    
    
    return result

print(process_sentence("I love Python"))