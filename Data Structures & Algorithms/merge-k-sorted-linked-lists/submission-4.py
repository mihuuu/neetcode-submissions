# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # divide and conquer (iterative)
        if not lists:
            return None
        
        while len(lists) > 1:
            newLists = []
            # merge two adjacent nodes as a pair
            for i in range(0, len(lists)-1, 2):
                merged = self.mergeTwoLists(lists[i], lists[i+1])
                newLists.append(merged)
            # add the last single node
            if len(lists) % 2 == 1:
                newLists.append(lists[-1])
            lists = newLists
        
        return lists[0]

    # conquer
    def mergeTwoLists(self, l1, l2):
        dummy = ListNode()
        cur = dummy
        while l1 and l2:
            if l1.val < l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next
            cur = cur.next
        
        if l1:
            cur.next = l1
        if l2:
            cur.next = l2
        
        return dummy.next
        
        