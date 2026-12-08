class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp ={}
        for num in nums:
            if num in mapp:
                mapp[num] += 1
            else:
                mapp[num] = 1
        #{
        #1:1
        #2:2
        #3:3
        #}


        sorted_map = dict(sorted(mapp.items(), key=lambda item: item[1], reverse=True))
        #{
        #3:3
        #2:2
        #1:1
        #}

        res = []
        i = 0
        for key in sorted_map:
            res.append(key)
            i += 1
            if i == k:
                break

        return res
            
    #Time: O(n) + O(nlogn) + O(n) + O(k) = Onlogn
    #space: O(n)


        