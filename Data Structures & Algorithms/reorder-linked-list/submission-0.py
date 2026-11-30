# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        dummy = tail = ListNode() 

        slow = head
        fast = head 

        while fast.next and fast.next.next: 
            slow = slow.next
            fast = fast.next.next 
        
        l1 = head 
        l2 = self.reverse(slow.next)
        slow.next = None 

        while l2: 
            temp1 = l1.next 
            temp2 = l2.next 

            l1.next = l2
            l1.next.next = temp1 
            
            l1 = temp1 
            l2 = temp2
        
        return dummy.next
    
    def reverse(self, head):
        prev = None 
        curr = head 
        while curr: 
            temp = curr.next
            curr.next = prev 
            prev = curr
            curr = temp 
        return prev 