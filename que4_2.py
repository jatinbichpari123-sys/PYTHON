num=int(input("enter the numbers"))
n=[]
n.append(num)
sum=0
for i in num :
    if i % 2 != 0 :
        sum=sum+1
print("sum of odd numbers  " , sum)