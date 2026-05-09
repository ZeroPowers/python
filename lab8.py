def parallel_process_a(*args):

  for arg in args: 
    print(arg+1)

parallel_process_a(1,2,3,4,5)

def p_square(*args):
  return [arg**2 for arg in args]

#testing purpose
def p_sum(*args):
  return sum(args)


#parallel processing
def parallel_process_b(*args, **functions):

  result_list = []

  for function_name, function in functions.items():
    result_list.append(function(*args))

  return result_list

result = parallel_process_b(1,2,3,4,5,function_p_square=p_square, function_p_sum=p_sum)

#debugging and interface
for index, result_item in enumerate(result, 1):
  print("Result for function no.{0} is : {1}".format(index,result_item))

#testing
def p_square(*args):
  return [arg**2 for arg in args]

#testing
def p_sum(*args):
  return sum(args)

#parallel processing
def parallel_process_c(*args, **functions):

  result_dictionary={}

  for function_name, function in functions.items():
    result_dictionary[function_name] = function(*args)

  return result_dictionary


result = parallel_process_c(1,2,3,4,5,function_p_square=p_square, function_p_sum=p_sum)

print(result)#debugging