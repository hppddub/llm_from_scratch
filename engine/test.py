import math
import scalar

# test scalar.pys
def test_scalarpy():
    array = [1, 2, 3, 4, 5]
    result1 = scalar.scalar_add(array, 3)
    print(result1)

    array = [1, 2, 3, 4, 5]
    result2 = scalar.scalar_sub(array, 3)
    print(result2)

    array = [1, 2, 3, 4, 5]
    result3 = scalar.scalar_div(array, 3)
    print(result3)

    array = [1, 2, 3, 4, 5]
    result4 = scalar.scalar_mult(array, 3)
    print(result4)

    array = [1, 2, 3, 4, 5]
    result5 = scalar.scalar_exp(array)
    print(result5)

    array = [1, 2, 3, 4, 5]
    result6 = scalar.scalar_expon(array, 3)
    print(result6)

    array = [1, 2, 3, 4, 5]
    result7 = scalar.scalar_ln(array)
    print(result7)

    array = [1, 2, 3, 4, 5]
    result8 = scalar.scalar_sqrt(array)
    print(result8)

    array = [-1, 0, 1, 2, 3, 4, 5]
    result9 = scalar.scalar_relu(array)
    print(result9)

test_scalarpy()
