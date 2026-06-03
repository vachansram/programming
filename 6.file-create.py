import pickle
while True:
    x=int(input("1- create file,  2-read file,  3-over 90,   3-exit"))
    if x==1:
        wfd=open("std.dat","wb")
        wfd90=open("std90.dat","wb")
        n=int(input("num of stds: "))
        for _ in range(n):
            name=input("name: ")
            em=int(input("em: "))
            lm=int(input("lm: "))
            s1=int(input("s1: "))
            s2=int(input("s2: "))
            s3=int(input("s3: "))
            perc=(em+lm+s1+s2+s3/500)*100
            data=[name,em,lm,s1,s2,s3,perc]
            pickle.dump(data,wfd)
            if perc>=90:
                pickle.dump(data,wfd90)
        wfd.close()
        wfd90.close()
    elif x==2:
        f=open("std.dat","rb")
        try:
            while True:
                p=pickle.load(f)
                print(p)

        except:
            f.close()        
    elif x==3:
        f=open("std90.dat","rb")
        try:
            while True:
                p=pickle.load(f)
                print(p)
        except:
            f.close()