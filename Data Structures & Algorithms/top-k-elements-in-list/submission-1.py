from collections import Counter 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
         counter_dict = Counter(nums)
         sorted_counter_reversed = sorted(counter_dict.items(),
         key=lambda x :x[1],reverse=True)
         new_x = []
         for i in sorted_counter_reversed:
             new_x.append(i[0])
         return new_x[:k]


# [1,2,2,3,3,3]
# 1:1
# 2:2
# 3:3

        