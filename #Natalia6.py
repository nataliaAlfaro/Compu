#Natalia Alfaro
#Ask the user a number to create
#An in verted triangle

n = int(input("Introduce la altura del " \
"triangulo (Dame un entero):\n"))
for i in range(1,n+1,2):
    
    
    for j in range(i,0,-2):
        
        print(j,end="")
    
    
    print("")
