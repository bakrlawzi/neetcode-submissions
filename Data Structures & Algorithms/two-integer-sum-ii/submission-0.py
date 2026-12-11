from collections import defaultdict
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        _hashmap = {}
        for i in range(len(numbers)):
            _hashmap[numbers[i]] = i
        print(_hashmap)
        for i in range(len(numbers)):
            difference = target-numbers[i]
            if difference in _hashmap:
                print(difference)
                result  =  [i+1,_hashmap[difference]+1] 
                return result
        return []


        