
class node:
    def __init__(self,val):
        self.data=val
        self.next=None
def createSLL(arr):
    head = None
    if(head==None):
        
        head=node(val)
        temp=head
    else:
        temp.next=node(val)
        temp=temp.next 
    return head

arr=[1,2,3]
print(createSLL(arr))

