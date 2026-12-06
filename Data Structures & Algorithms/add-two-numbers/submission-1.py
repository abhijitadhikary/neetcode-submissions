# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        if not l1:
            return l2
        elif not l2:
            return l1

        head_l_sum = ListNode(-1)
        l_sum = head_l_sum
        
        carry_c = 0

        while l1 and l2:
            sum_c = l1.val + l2.val + carry_c
            flag_carry = False

            digit_c = sum_c % 10
            carry_c = sum_c // 10
            flag_carry = False if carry_c == 0 else True
            
            l_sum.next = ListNode(digit_c)
            l_sum = l_sum.next

            l1 = l1.next
            l2 = l2.next
                
        while l1:
            sum_c = l1.val + carry_c
            flag_carry = False

            digit_c = sum_c % 10
            carry_c = sum_c // 10
            flag_carry = False if carry_c == 0 else True
            
            l_sum.next = ListNode(digit_c)
            l_sum = l_sum.next

            l1 = l1.next
        
        while l2:
            sum_c = l2.val + carry_c
            flag_carry = False

            digit_c = sum_c % 10
            carry_c = sum_c // 10
            flag_carry = False if carry_c == 0 else True
            
            l_sum.next = ListNode(digit_c)
            l_sum = l_sum.next
            
            l2 = l2.next
        
        if flag_carry:
            l_sum.next = ListNode(carry_c)

        return head_l_sum.next
        