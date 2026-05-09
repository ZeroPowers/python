from operation import p_sum, p_square, p_multiply
from processing import parallel_process

#hardcoded 2 lists
list1 = [1,2,3,4,5,6]
list2 = [7,8,9,10,11,12]

#demonstration
sum_result = p_sum(*list1,*list2)
square_result = p_square(*list1,*list2)
multiply_result = p_multiply(*list1,*list2)

print("Sum result: {}".format(sum_result))

print("Square result: {}".format(square_result))

print("Multiply result: {}".format(multiply_result))

print("\n")


#demonstration
result = parallel_process(
    *list1,*list2,
    function_sum_result=p_sum, function_result=p_square, function_multiply_result=p_multiply)

print(result)
