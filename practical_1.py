import math
query_embedding = [0.8, 0.2, 0.1]

vocab = {
    "hello": 0,
    "hi": 1,
    "car": 2
}

embedding_table = {
    0: [0.8, 0.2, 0.1],
    1: [0.7, 0.3, 0.1],
    2: [0.1, 0.9, 0.8]
}

rev_dict = {}




highest_score = -1
best_match = None

for token_id, embedding in embedding_table.items():

    dot_product = 0

    for i in range(len(query_embedding)):
        multi = query_embedding[i] * embedding[i]
        dot_product += multi

    print("Dot product : ",token_id, dot_product)


    total = 0

    for i in query_embedding :
            square = i ** 2
            total = total + square
    magnitude_a = math.sqrt(total)
    print("mag_a : ",token_id,magnitude_a)

    total = 0

    for i in embedding :
            square = i ** 2
            total = total + square
    magnitude_b = math.sqrt(total)
    print("mag_b : ",token_id,magnitude_b)

    cosine_similarity = dot_product / (magnitude_a * magnitude_b)
    print("Token:", token_id, "Similarity:", cosine_similarity)

    if cosine_similarity > highest_score:
        highest_score = cosine_similarity
        best_match = token_id

    


print("Best match:", best_match)
print("Highest similarity:", highest_score)


for i,v in vocab.items():
      rev_dict[v] = i
      best_word = rev_dict[best_match]
print("Best word : ", best_word)

