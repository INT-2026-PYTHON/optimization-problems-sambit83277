## 2. Pair with Given Difference
def has_pair_brute(nums, k):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if abs(nums[i] - nums[j]) == k:
                return True

    return False
def has_pair_fast(nums, k):
    s = set(nums)

    for num in nums:
        if num + k in s or num - k in s:
            return True

    return False
nums = [1, 5, 3, 4, 2]
k = 3
print("Brute Force:", has_pair_brute(nums, k))
print("Optimized:", has_pair_fast(nums, k))
print("Brute Force Time Complexity: O(n^2)")
print("Optimized Time Complexity: O(n)")
