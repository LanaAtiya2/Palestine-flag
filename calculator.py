while True:
    operation = input("Enter operation (add, subtract, multiply, divide, modulo, break to exit): ") 
    if(operation=="break"):
        break 
    a=int(input("Write the first number: "))
    b=int(input("Write the second number: "))
    if(operation=="add"):
        print(a,"+",b,"=",(a+b)) 
    elif(operation=="subtract"):
        print(a,"-",b,"=",(a-b))
    elif(operation=="multiply"): 
        print(a,"*",b,"=",(a*b)) 
    elif(operation=="modulo"):
        print(a,"%",b,"=",(a%b))
    elif(operation=="divide"): 
        if(b!=0): 
            print(a,"/",b,"=",(a/b))
        else: 
            print("Error: You cannot divide by zero!") 
    else:
            print("invalid operation.")
