import math

def calculate_magnitude(vector):

    magnitude = 0 

    for i in range(len(vector)): 
        magnitude += vector[i] **2 
        
    magnitude = math.sqrt(magnitude) 
    
    return magnitude 

def cosine_similarity(vector_a, vector_b):
    if len(vector_a) != len(vector_b):
        raise ValueError("Vectors must have the same dimensions")

    dot_product = 0

    for i in range(len(vector_a)):
        dot_product = vector_a[i] * vector_b[i]


    magnitude_a = calculate_magnitude(vector_a)
    magnitude_b = calculate_magnitude(vector_b)

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError("Cannot calculate similarity for a zero vector")

    similarity = dot_product / (magnitude_a * magnitude_b) 
    return similarity


print(calculate_magnitude([3, 4]))
print(calculate_magnitude([6, 8]))
