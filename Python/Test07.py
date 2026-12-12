# n=int(input('Enter number: '))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# print(sum)
# if sum==n:
#     print('Perfect number')
# else:
#     print('Not a perfect number')


# ###############################
# n=int(input('Enter number: '))
# temp=n
# sum=0
# while temp>0:
#     i=temp%10
#     fact=1
#     for j in range(1,i+1):
#         fact*=j
#     sum+=fact
#     temp//=10
# if sum==n:
#     print('Strong number')
# else:
#     print('Not a strong number')



# #####################
# n=int(input('Enter the number: '))
# m=int(input('Enter the number: '))
# gcd = 0
# if n>m:
#     small=m
# else:
#     small = n
#     for i in range(1,small+1):
#         if n%i==0 and m%i==0:
#             gcd = i
# print(gcd)



##################
n=int(input('enter the number: '))
temp=n+1
while temp>0:
    if temp>1:
        for i in range(2,temp):
            if temp%i==0:
                break
        else:
            print(temp)
            break
    temp+=1



n=int(input('Enter the number: '))
while True:
    n+=1
    temp=n
    rev=0
    while temp>0:
        digit=temp%10
        rev=rev*10+digit
        temp//=10
    if rev==n:
        print(n)
        break