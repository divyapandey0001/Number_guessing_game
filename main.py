import random 
n=random.randint(1,100)
a =-1
guesses=0
while(a !=n):
    guesses +=1
    a = int(input("guesses the random:"))
    if(a>n):
        print("lower number please ")

    elif(a<n):
        print("higher number please")
        guesses+=1

print(f"you have guesses the number{n} correctly in {guesses}attempt")             