class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefix_map = {0: 1}
        r = 0
        count = 0
        prefix_sum = 0

        # prefix_s = 2, 1, 2, 4
        # prefix_m { 0:1 2:3,  1:1, 4:1}

        for r in range(len(nums)):
            prefix_sum += nums[r]

            # check if exist
            target = prefix_sum - k
            count += prefix_map.get(target, 0)

            #store into map
            prefix_map[prefix_sum] = prefix_map.get(prefix_sum, 0) + 1
        return count

    #1st prefix_s = 2, target = 2-2=0, count =1, prefix_map[2]= 1
    #2nd prefix_s = 1, target = 1 -2 = -1, count = 1, prefix_map[1] = 1
    #3rd prefix_s = 2, target= 2-2=0, count=2, prefix_map[2] =2
    #4th prefix_s = 4, target=2, count -4, prefix
