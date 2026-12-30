import math
import scalar 

# this stuff is 2 vector operations as opposed to scalar.py which is one scalar and one vector

# element wise addition
def add(u, v):
    result = []
    if(len(u) != len(v)):
        return result
    else:
        for i in range(len(u)):
            result.append(u[i] + v[i])
    return result

# element wise subtraction
def sub(u, v):
    result = []
    if(len(u) != len(v)):
        return result
    else:
        for i in range(len(u)):
            result.append(u[i] - v[i])
    return result

# element wise multiplication
def mult(u, v):
    result = []
    if(len(u) != len(v)):
        return result
    else:
        for i in range(len(u)):
            result.append(u[i] * v[i])
    return result

# element wise division
def div(u, v):
    result = []
    if(len(u) != len(v)):
        return result
    else:
        for i in range(len(u)):
            result.append(u[i] / v[i])
    return result

# sums up the values of elements of a vector into one value
def sum(u):
    result = 0
    for i in range(len(u)):
        result += u[i]
    return result

# average
def mean(u):
    return sum(u) / len(u)

# dot product
def dot(u, v):
    return sum(mult(u, v))

# variance
# divides by n - correction: 1 matches torch.var, 0 is what layernorm uses
def variance(u, correction = 1):
    avg = mean(u)
    result = 0
    for i in range(len(u)):
        result += ((u[i] - avg) ** 2)
    return result / (len(u) - correction)

# argmax
def argmax(u):
    index = 0
    temp = u[0]
    for i in range(1, len(u)):
        if(u[i] > temp):
            temp = u[i]
            index = i
    return index

# l2 norm -> vector to scalar ([3, 4] -> 5)
def l2norm(u):
    u = scalar.expon(u, 2)
    return math.sqrt(sum(u))

# l2 normalization -> vector to unit vector
def l2normalization(u):
    norm = l2norm(u)
    return scalar.div(u, norm)

# cosine similarity
def cos_sim(u, v):
    return (dot(u, v) / (l2norm(u) * (l2norm(v))))

# softmax
def softmax(u):
    big = max(u)
    u = scalar.sub(u, big) #helps prevent overflow on extreme cases
    u = scalar.exp(u)
    return scalar.div(u, sum(u))

# outer product (2x1 X 1x3 -> 2x3)
# assume first is vertical, second is horizontal
def outer_product(u, v):
    result = []
    for i in range(len(u)):
        row = []
        for j in range(len(v)):
            row.append(u[i] * v[j])
        result.append(row)
    return result