# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        #read number reverse, add, display reverse
        temp1=l1
        temp2=l2
        dummy=ListNode()
        curr=dummy
        carry=0
        while temp1 is not None or temp2 is not None or carry:
            n1=0
            n2=0
            if temp1 is not None:
                n1=temp1.val
                temp1=temp1.next

            if temp2 is not None:
                n2=temp2.val
                temp2=temp2.next
            
            s=n1+n2+carry
            carry=0
            if (s)>9:
                carry=1
                curr.next=ListNode(s%10)
                curr=curr.next
                
            else:
                curr.next=ListNode(s)
                curr=curr.next

        dummy=dummy.next
        return dummy

