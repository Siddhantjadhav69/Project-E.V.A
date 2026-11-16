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
        
    sentence = "I love Python"
    
    for word in sentence:
        token_ids.append(vocab.get(word))

    for token in token_ids:
        tokens = embedding_matrix.get(token)
        vectors.append(tokens)

    return vectors
t