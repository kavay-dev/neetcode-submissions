/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        ListNode head{};
        ListNode* mlist=&head;
        while(list1&&list2){
            if(list1->val<list2->val){
                mlist->next=list1;
                list1=list1->next;
            }
            else{
                mlist->next=list2;
                list2=list2->next;
            }
            mlist=mlist->next;
        }
        if (list1) {
            mlist->next = list1;
        } else {
            mlist->next = list2;
        }
    return head.next;
    }
};
