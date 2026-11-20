n = int(input())                      # 1줄: 9
arr = list(map(int, input().split())) # 2줄: 수열
x = int(input())                      # 3줄: 13

arr.sort()
num=0
left,right=0,n-1
while left<right:
    sum_val=arr[left]+arr[right]
    if sum_val==x:
        num+=1
        left+=1
        right-=1
    elif sum_val<x:
        left+=1
    else:
        right-=1
print(num)