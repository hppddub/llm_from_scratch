import math
import scalar

# test scalar.pys
def test_scalarpy():
    array = [1, 2, 3, 4, 5]
    result1 = scalar.add(array, 3)
    print(result1)

    array = [1, 2, 3, 4, 5]
    result2 = scalar.sub(array, 3)
    print(result2)

    array = [1, 2, 3, 4, 5]
    result3 = scalar.div(array, 3)
    print(result3)

    array = [1, 2, 3, 4, 5]
    result4 = scalar.mult(array, 3)
    print(result4)

    array = [1, 2, 3, 4, 5]
    result5 = scalar.exp(array)
    print(result5)

    array = [1, 2, 3, 4, 5]
    result6 = scalar.expon(array, 3)
    print(result6)

    array = [1, 2, 3, 4, 5]
    result7 = scalar.ln(array)
    print(result7)

    array = [1, 2, 3, 4, 5]
    result8 = scalar.sqrt(array)
    print(result8)

    array = [-1, 0, 1, 2, 3, 4, 5]
    result9 = scalar.relu(array)
    print(result9)

def test_vectorpy():
    print("WIP")
    #WIP

test_scalarpy()
