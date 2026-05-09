## Homework Lab 1 Farcas Vlad

##II
##1

##1. The statement is not entirely true, while it is a good practice to add comments to the code written, obsolete comments can cause confusion and can lead to false information. Is is better to update the comments after any changes to the code or to be removed.
##2. The statement is partially true because it really depends what it is written in the specific comment. If the comments are excessive, not updated and vague, they might not be helpful and actually confusing. But if the comment is well-written, it can help improve the speed of understanding the code.
##3. The statement is true. It is not needed a comment for everything, it might be helpful to put meaningful names to the variables instead of comments for a easier reading of the code.
##4. The statement is true, well-written comments help people read and understand the code a lot easier, especially for a group.


##2

##1. The statement is true, in Phyton, code blocks are defined by their identation level.
##2. The statement is mostly true,  if an exception is raised within a code block, the interpreter will attempt to handle the exception according to the program's error-handling logic. If the error is caught and handled, execution may continue with the next statement after the error. If the error is not caught, the program may terminate, and the subsequent statements in that block may not be executed.
##3. The statement is not entirely true, Code inside conditional branches and loops does constitute a code block in Python. The code within an indented block following an "if" statement or loop is considered part of the block and is executed based on the condition specified. The same rules for indentation apply to these code blocks as with other code blocks.
##4. The statement is true. Code blocks create their own execution frames or scopes in Python.


##3

##1. The statement is not true, Python does not require explicit declaration of variables before assigning values to them. Variables are created when you assign a value to them.
##2. The statement is mostly treu, but there are cases when it can appear an error instead of no result.
##3. The statement is true, Python does not allow starting a variable with a digit, but it can contain it.
##4. The statement is true, Python allows starting a variable name with a special character.

##4
i_1 = 1
i_2 = i_1 + 1
del i_2

##III
##1
val_1 = float("3")
val_2 = float("2.0")
val_3 = float(".1")

avg= (val_1+val_2+val_3)/3
print(avg)

expon= val_1**val_2**val_3
print(expon)

##2
name = "John"
surname = "Smith"
age = 50

print("Name:\t\t",name)
print ("Surname:\t",surname)
print ("Age:\t\t", age)

##3

source_array = list(range(0, 100))  
index_array = source_array[::2][:50]  
print(index_array)


source_array = list(range(0, 100))  
index_array = source_array[::3][:17]  
print(index_array)