class NumArray:

    def __init__(self, nums: List[int]):
        
        prefix_s = 0
        self.prefix_arr = [0]
        for i in range(len(nums)):
            prefix_s += nums[i]
            self.prefix_arr.append(prefix_s)
        
        

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix_arr[right+1] - self.prefix_arr[left]
        

        

        


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)