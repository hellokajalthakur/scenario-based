n=int(input())
empIds=list(map(int,input().split()))
even=[]
for id in empIds:
    if(id%2==0):
        even.append(id)
if(len(even)==0):
    print(-1)
else:
    print(even)