stu=int(input())
count=0
for i in range(stu):
    var=input().split()
    marks=int(var[0])
    att=int(var[1])
    if marks>=75 and att<=80:
        count=count+1
print(count)