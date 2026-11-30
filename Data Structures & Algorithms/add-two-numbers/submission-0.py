# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        curr1 = l1 
        curr2 = l2 

        dummy = tail = ListNode()

        carry = 0 

        while curr1 or curr2 or carry:
            v1 = curr1.val if curr1 else 0 
            v2 = curr2.val if curr2 else 0
            sum = v1 + v2 + carry 
            if sum >= 10: 
                tail.next = ListNode((sum % 10))
                carry = sum // 10 
            else: 
                tail.next = ListNode(sum)
                carry = 0 
            curr1 = curr1.next if curr1 else None 
            curr2 = curr2.next if curr2 else None 
            tail = tail.next
        
        return dummy.next 
            