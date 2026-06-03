def parray(b,n):
    for i in range(n):
        for j in range(n):
            print(b[i][j], end=" ")
        print()
    print()
    print()
    

def emptb(arr,n):
    b = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        b.append(row)
    return(b)    



def r90(b,arr,n):
    print("90")
    for i in range(n):
        for j in range(n):
            b[j][n-1-i]=arr[i][j]
    parray(b,n)
    
    

def r180(b,arr,n):
    print("180")
    for i in range(n):
        for j in range(n):
            b[i][j]=arr[n-i-1][n-j-1]
    parray(b,n)



def r270(b,arr,n):
    print("270")
    for i in range(n):
        for j in range(n):
            b[n-1-j][i] = arr[i][j]  
    parray(b,n)


def ev(arr):
    n=len(arr)

    b=emptb(arr,n)
    print("original")
    parray(arr,n)

    r90(b,arr,n)

    r180(b,arr,n)
    
    r270(b,arr,n)
    

arr=[[1,2],[3,4]]
ev(arr)