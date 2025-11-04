a=int(input(" Enter the value b/w 5 and 10 :"))
  
if (a<5 or a>10):
    raise ValueError(" value  sholud be b/w 5 and 10 ")
else:
    print(f"the value is : {int(a)}")