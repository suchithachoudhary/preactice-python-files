

#set the right most bits here simply we will be 1 for example 10000 will be 01111 and 100100 1ill e 100011 
#there will & operator on n and n-16
n=int(input())
print (n&(n-1))