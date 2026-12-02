#Name: Luyanda
#Surname: Zameko
#Stu. No.: 4235991

#-------------Question 1--------------#

print("\n\t#-------------Question 1--------------#")

A = [11, 12, 12, 12, 12, 12, 12, 12, 12, 11]
B = [11, 14, 16, 18, 20, 20, 18, 16, 14, 11]
C = [11, 16, 15, 15, 15, 15, 15, 12, 16, 11]
D = [11, 16, 12, 15, 15, 15, 15, 15, 16, 11]

x = (33*1)/5

r_values = [0.08*x, 0.09*x, 0.14*x]

for r in r_values:
    a = 0 #for sequence A
    b = 0 #for sequence B
    c = 0 #for sequence C
    d = 0 #for sequence D


    for i in range(10):
        a = a + (1+r)**(-(i+1)) * A[i]
        b = b + (1+r)**(-(i+1)) * B[i]
        c = c + (1+r)**(-(i+1)) * C[i]
        d = d + (1+r)**(-(i+1)) * D[i]

    print("\nFor r = " + str(r))
    print("A = "+str(round(a,2)))
    print("B = "+str(round(b,2)))
    print("C = "+str(round(c,2)))
    print("D = "+str(round(d,2)))
    
    print()
    
    if a > b and a > c and a>d:
        print("When r = " + str(r)+", the profitable option is A")
    elif b > a and b > c and b>d:
        print("When r = " + str(r)+", the profitable option is B")
    elif c > a and c > b and c>d:
        print("When r = " + str(r)+", the profitable option is C")

    elif d>a and d>b and d>c:
        print("When r = " + str(r)+", the profitable option is D")
    print()





#-------------Question 2--------------# 
         
print("\n\n\t#--------Question 2----------#\n")

n = 33 #number of months

L = n*100000  #mortgage loan amount

r = 0.1025/12 #interest rate compounded monthly

alpha = 1 + r

A = L*r/(1-alpha**(-n))

print("\nThe value of A is "+str(round(A,2))+"\n")

R = [0] * (n + 1)   # Remaining balance
I = [0] * (n + 1)   # Interest
P = [0] * (n + 1)   # Principal

R[0] = L   # Remaining amount at month zero

for j in range(1,n+1):
    
    R[j] = (L*(alpha**n - alpha**j))/(alpha**n - 1) #Remaining balance after paying
    I[j] = r*R[j-1] #interest for month j
    P[j] = A - I[j] #principal for month j


j = int(n/2)
print("\nThe additional loan principal after the payment has been made at the end of month " + str(j) + " (R_j) is " +str(round(R[j],2)))
print("\nThe amount of the payment during month "+str(j)+" that is for interest (I_j) is "+str(round(I[j],2)))
print("\nThe amount of the payment during month "+str(j)+" that is  for principal reduction (P_j) is "+ str(round(P[j],2)))