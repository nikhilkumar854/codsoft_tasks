import string
import random
def generate_password(length):
  s1 = string.ascii_lowercase
  s2 = string.ascii_uppercase
  s3 = string.digits
  s4 = string.punctuation
  s=[]
  s.extend(list(s1))
  s.extend(list(s2))
  s.extend(list(s3))
  s.extend(list(s4))
  password = ""
  for i in range(length):
      password += random.choice(s)
  return password    

print("==== Password Generator ==== ")
length = int(input("Enter the length of password : "))

if length <=0:
    print("please enter valid positive number.")
else:
    password = generate_password(length)
    print("Generated password = ", password)    