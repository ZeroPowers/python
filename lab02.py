#1
units=range(1,501)
price=0
for i in units:
  if i < 101:
    price+=5.0
  elif i<201:
    price+=7.5
  else:
    price+=10.0
print("The total price for 500 units is : ", price)



#2
pays=[133, 50, 2690, 5450, 150, 1043]
threshold=max(pays) * 0.75

s_pays=[]
l_pays=[]

for i in pays:
    if i<=threshold:
        s_pays.append(i)
    else:
        l_pays.append(i)

print("Standard Payments:", s_pays)
print("Large Payments:", l_pays)


#3
import random

dict_value = {1: "saple_mass", 2: "impurity_mass"}

list_mass =[]
for i in range(100):
  list_mass.append(random.randint(50, 100))

list_imp =[]
for i in range(100):
  list_imp.append(random.uniform(5, 0.2*list_mass[i]))

print("List of mass is : ", list_mass)
print("List of impurity is : ", list_imp)

i=0
list=[]
def func (list_mass, list_imp):
  s=0
  for i in range(100):
      s+=list_imp[i]
      list.append(list_mass[i])
      list.append(list_imp[i])
      
      if s>0.1*sum(list_mass):
        print("Incorect")
        break
  print(list)
  return s

func(list_mass, list_imp)

print(sum(list_mass) ,"/n", sum(list_imp) ,"/n" ,sum(list_imp)/sum(list_mass))