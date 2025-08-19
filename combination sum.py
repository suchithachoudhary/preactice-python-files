#the combination a same num can be taken infinite times
#the sum of the subset elememnts when substracted with the target then it results in the 0
#base condition are {target<0} and {ind==len(arr)} then return and if {targect == 0}then append
def generate(ind,curr_subset,ans,candidates,target):
    if(target==0):
        ans.append(curr_subset.copy())
        return
    if(target<0):
        return
    if(ind==len(arr)):
        return
    curr_subset.append(candidates[ind])
    generate(ind,curr_subset,ans,candidates,target-candidates[ind])
    curr_subset.pop()
    generate(ind+1,curr_subset,ans,candidates,target)
def CombinationSum(candidates: List[int],target: int)-> List[List[int]]:
    ind=0
    curr_subset=[]
    ans=[]
    generate(ind,curr_subset,ans,candidates,target)
    return ans
arr=list(map(int,input().split()))
print(CombinationSum(arr,target))
