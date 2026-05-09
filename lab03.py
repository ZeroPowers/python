#1  A

fuel_mat = []

for r in range (10):
  r_data=[]
  for c in range (10):
    fuel_con=abs((c-r)*10)
    r_data.append(fuel_con)
  fuel_mat.append(r_data)

for r in fuel_mat:
  for val in r:
    print(val,end = "\t")
  print()

#1  B

import random

prev_pos=0
current_pos=0
fuel_cons=0
fuel_total=1000

nr_of_moves=random.randint(0,100)

robot_data=(prev_pos,current_pos,fuel_cons,fuel_total)
print("Starting point",robot_data)

def surr_robot_move_data():
  global prev_pos,current_pos,fuel_cons,fuel_total
  
  prev_pos=current_pos 
  
  current_pos=random.randint(0,9) 
  
  fuel_cons=fuel_mat[prev_pos][current_pos] 
  
  fuel_total=fuel_total-fuel_cons 
  
  robot_data=(prev_pos,current_pos,fuel_cons,fuel_total) 
  
  return robot_data

for i in range(nr_of_moves):
  robot_data=surr_robot_move_data()
  if (fuel_total>0):
    print("Movement",i+1,robot_data)
  else:
    print("If another moevement happens, robot risks remaining out of fuel, please refuel first")
    break



#2

customer_rev = [
   "Amazing service! Fast delivery and great customer support.",
   "This product is an excellent choice. It offers outstanding value for its price, and the features are truly remarkable.",
   "I've had a terrible experience with this company. My product broke within hours of use, and their customer support was unhelpful.",
   "This product is both comfortable and practical, making it an ideal choice for those in need."
   "I'm not a fan of the color, but the product itself is fantastic.",
   "The product is very good, with a reasonable price and amazing features.",
   "Love the product, but I should have chosen another color"
   ]
good_keyw=[
    "amazing", "great", "excellent", "fantastic", "ideal",
    "comfortable", "practical", "good", "reasonable", "love"
   ]

keyw_found=[]

#A
for rev in customer_rev:
    rev_kw=set()
    for k_word in good_keyw:
        if k_word in rev.lower():  
            rev_kw.add(k_word)
    keyw_found.append(rev_kw)

print("Keywords sets found for each review: ")
for k_words_set in keyw_found:
    print(k_words_set)

#B
good_rev=[]
for i, k_words_set in enumerate(keyw_found):
    if len(k_words_set)>=3:
        good_rev.append(customer_rev[i])

print("\nCustomer Reviews with at least 3 keywords :")
for customer_rev in good_rev:
    print(customer_rev)
