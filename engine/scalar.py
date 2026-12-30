import math

# this stuff, although it says "scalar", is really just scalar and another array/vector

# scalar addition
# add a scalar value to each element of an array
def add(array, scalar):
    result = []
    for i in range(len(array)):
        result.append(array[i] + scalar)
    return result

# scalar subtraction
# subtract a scalar value from each element of an array
def sub(array, scalar):
    result = []
    for i in range(len(array)):
        result.append(array[i] - scalar)
    return result

# scalar division
# divide each element of an array by a scalar value
def div(array, scalar):
    result = []
    for i in range(len(array)):
        result.append(array[i] / scalar)
    return result

# scalar multiplication
# multiply each element of an array by a scalar value
def mult(array, scalar):
    result = []
    for i in range(len(array)):
        result.append(array[i] * scalar)
    return result

# scalar exponentiation
# exponentiate each element of an array by a scalar exponential value
def expon(array, scalar):
    result = []
    for i in range(len(array)):
        result.append(array[i] ** scalar)
    return result

# scalar natural logarithm
# take the natural logarithm of each element of an array
def ln(array):
    result = []
    for i in range(len(array)):
        result.append(math.log(array[i]))
    return result

# scalar exponential
# take e to the power of each element of an array
def exp(array):
    result = []
    for i in range(len(array)):
        result.append(math.e ** array[i])
    return result

# scalar square root
# trivial by duh no explaination needed on each element
def sqrt(array):
    result = []
    for i in range(len(array)):
        result.append(math.sqrt(array[i]))
    return result

# scalar relu
# does relu on each element
def relu(array):
    result = []
    for i in range(len(array)):
        if array[i] < 0:
            result.append(0)
        else:
            result.append(array[i])
    return result