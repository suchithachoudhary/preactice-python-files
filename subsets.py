#bassicallyy subsets of the arr id given 
# for a given arr the based on the lenght of the arr we will be indexing the bits from the back and then uhh will be writing the bit valve like bellow
#given arr =[(0)1,(1)2,(2)3] here leng is 3
#   2   1   0  it is index of the bits
#   0   0   0
#   0   0   1
#   0   1   0
#   0   1   1
#   1   0   0
#   1   0   1
#   1   1   0
#   1   1   1  if it is 1 take or 0 is not take
def generatesubsets(arr):
    n=len(arr)
    total_subsets=(1<<n)#4 
    ans=[]
    for val in range (total_subsets):
        subset = []
        for i in range(n):
            if(val&(1<<i)):#if 0(false) bits the it wont iterate
                subset.append(arr[i])
        ans.append(subset)
    return ans
arr=list(map(int,input().split()))
print(generatesubsets(arr))
