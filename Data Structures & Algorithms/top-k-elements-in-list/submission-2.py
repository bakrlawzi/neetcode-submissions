from collections import Counter 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
         counter_dict = Counter(nums)
         sorted_counter_reversed = sorted(counter_dict,
         key=counter_dict.get,reverse=True)
        #  new_x = []
        #  for i in sorted_counter_reversed:
        #      new_x.append(i[0])
         return sorted_counter_reversed[:k]


# [1,2,2,3,3,3]
# 1:1
# 2:2
# 3:3

        