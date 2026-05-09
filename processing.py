from operation import p_sum, p_square, p_multiply

def parallel_process(*args, **functions):

    result_dictionary = {}

    for function_name, function in functions.items():
        result_dictionary[function_name] = function(*args)

    return result_dictionary
