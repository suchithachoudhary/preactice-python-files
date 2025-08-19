

#check if it is n is 
#if the given n is a poer of 2 then it will in the form of 10000 or 100 
#then if apply & operator on n nd n-1 then it should be  10000 and 00000 her n is 16
n=int(input())
print(n&(n-1)==0) #returns true if nth bit is power of two else false