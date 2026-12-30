import math

# scalar addition
# add a scalar value to each element of an array
def scalar_add(array, scalar):
    for i in range(len(array)):
        array[i] += scalar
    return array

# scalar subtraction
# subtract a scalar value from each element of an array
def scalar_sub(array, scalar):
    for i in range(len(array)):
        array[i] -= scalar
    return array

# scalar division
# divide each element of an array by a scalar value
def scalar_div(array, scalar):
    for i in range(len(array)):
        array[i] /= scalar
    return array

# scalar multiplication
# multiply each element of an array by a scalar value
def scalar_mult(array, scalar):
    for i in range(len(array)):
        array[i] *= scalar
    return array

# scalar exponentiation
# exponentiate each element of an array by a scalar exponential value
def scalar_expon(array, scalar):
    for i in range(len(array)):
        array[i] **= scalar
    return array

# scalar natural logarithm
# take the natural logarithm of each element of an array
def scalar_ln(array):
    for i in range(len(array)):
        array[i] = math.log(array[i])
    return array

# scalar exponential
# take e to the power of each element of an array
def scalar_exp(array):
    for i in range(len(array)):
        array[i] = math.e ** array[i]
    return array

# scalar square root
# trivial by duh no explaination needed on each element
def scalar_sqrt(array):
    for i in range(len(array)):
        array[i] = math.sqrt(array[i])
    return array

# scalar relu
# does relu on each element
def scalar_relu(array):
    for i in range(len(array)):
        if array[i] < 0:
            array[i] = 0
    return array