class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        if not len(nums):
            return 0
        set_new = set(nums)
        count = 1
        max_element  = 0
        for i in set_new:
            if i-1 in set_new:
                continue
            else:
                keep_looping = True
                values = i
                while keep_looping:
                    values+=1
                    if values in set_new:
                        count+=1
                    else:
                        max_element = max(max_element,count)
                        keep_looping = False
                        count = 1
        return max_element
                    


                
        

