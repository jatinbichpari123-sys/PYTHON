a=[1,5,22,9,14,3,4,88,7]
evens=[]
odds=[]
for i in a :
    if i % 2 == 0 :
        evens.append(i)
    else :
        odds.append(i)
print("even numbers",evens)
print("odd numbers",odds)