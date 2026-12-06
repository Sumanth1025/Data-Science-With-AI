# #linear search
# def linear_search(arr,target):
#     found = False
#     for i in range(len(arr)):
#         if arr[i]==target:
#             print("Target found at index", i)
#             found=True
#     if found==False:
#         print("Target not found")
# arr=list(map(int,input().split()))
# target=int(input())
# linear_search(arr,target)




# #pointers
# def two_sum(arr, target):
#     found = False
#     for i in range(len(arr)-1):
#         for j in range(i+1, len(arr)):
#             if arr[i]+arr[j]==target:
#                 print("Numbers:",arr[i],arr[j])
#                 print("Indices:",i,j)
#                 found=True
#     if found==False:
#         print("No pair found")
# arr=list(map(int, input().split()))
# target=int(input())
# two_sum(arr,target)




# #Binary search
# def binary_search(arr,target):
#     left=0
#     right=len(arr)-1
#     while left<=right:
#         mid=(left+right)//2
#         if arr[mid]==target:
#             return mid
#         elif arr[mid]>target:
#             right=mid-1
#         else:
#             left=mid+1
#     return 0
# arr = list(map(int,input().split()))
# target = int(input())
# result = binary_search(arr,target)
# if result != -1:
#     print("Target found at index",result)
# else:
#     print("Target not found")