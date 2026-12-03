class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        nums.sort() # NEW

        def dfs(path, start, total):
            # find a valid path
            if total == target:
                res.append(path[::])
            if total > target:
                return
            # avoid dup: start from current index
            for i in range(start, len(nums)):
                # early stop: no need to check larger nums (sorted)
                if total + nums[i] > target:
                    break
                path.append(nums[i])
                dfs(path, i, total + nums[i])
                path.pop()
        
        dfs(path, 0, 0)
        return res