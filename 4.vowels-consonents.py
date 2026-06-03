vowels="aeiouAEIOU"
v=c=u=l=0
fname= input("file name: ")

with open (fname,"r") as f:
    text=f.read()
    for char in text:
        if char.isalpha():
            if char.isupper():
                u=u+1
            elif char.islower():
                l=l+1
            
            if char in vowels:
                v+=1
            else:
                c+=1

print("vowels:",v,"   consonents: " ,c,"   upper: ", u,"   lower: ",l)
