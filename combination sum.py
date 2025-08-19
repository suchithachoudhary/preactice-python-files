#the combination a same num can be taken infinite times
#the sum of the subset elememnts when substracted with the target then it results in the 0
#base condition are {target<0} and {ind==len(arr)} then return and if {targect == 0}then append
from typing import List

def generate(ind, curr_subset, ans, candidates, target):
    if target == 0:
        ans.append(curr_subset.copy())
        return
    if target < 0:
        return
    if ind == len(candidates):
        return
    curr_subset.append(candidates[ind])
    generate(ind, curr_subset, ans, candidates, target - candidates[ind])
    curr_subset.pop()
    generate(ind + 1, curr_subset, ans, candidates, target)

def combinationSum(candidates: List[int], target: int) -> List[List[int]]:
    ans = []
    generate(0, [], ans, candidates, target)
    return ans

