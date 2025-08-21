num=[1,2,3,4,5,6]
target=7

for i in range(len(num)):
    for j in range(i+1,len(num)):
     if(num[i]+num[j]==target):
        print(num[i],num[j])
