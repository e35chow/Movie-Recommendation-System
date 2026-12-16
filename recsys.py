# recsys.py: functions for building recommender systems
import math


def similarity(vector1, vector2):
    """Returns the cosine similarity of vector1 and vector2, two lists of
    numbers of the same length. If either vector is all zeros, the
    similarity is 0.0."""
    dot_product = 0.0
    sum_squares1 = 0.0
    sum_squares2 = 0.0
    for i in range(len(vector1)):
        dot_product = dot_product + vector1[i] * vector2[i]
        sum_squares1 = sum_squares1 + vector1[i] * vector1[i]
        sum_squares2 = sum_squares2 + vector2[i] * vector2[i]
    if sum_squares1 == 0.0 or sum_squares2 == 0.0:
        return 0.0
    return dot_product / (math.sqrt(sum_squares1) * math.sqrt(sum_squares2))