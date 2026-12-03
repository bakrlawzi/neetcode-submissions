from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        repeated_value_dict =  Counter(nums)
        for key,value in repeated_value_dict.items():
            if value>1:
                return True
        return False

    

        