# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        l1=[]
        l2=[]
        temp1=list1
        temp2=list2
        while temp1 is not None or temp2 is not None:
            if temp1 is not None:
                l1.append(temp1.val)
                temp1=temp1.next
            if temp2 is not None:
                l2.append(temp2.val)
                temp2=temp2.next
        resL=l1+l2
        resL.sort()
        dummy=ListNode()
        curr=dummy
        for i in range(len(resL)):
            curr.next=ListNode(resL[i])
            curr=curr.next
        return dummy.next
