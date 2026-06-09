## 4. Count Pairs with Given Sum 
def count_pairs_brute(nums, target):
    count = 0

    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                count += 1

    return count
def count_pairs_fast(nums, target):
    freq = {}
    count = 0

    for num in nums:
        complement = target - num

        if complement in freq:
            count += freq[complement]

        freq[num] = freq.get(num, 0) + 1

    return count
nums = [1, 5, 7, -1, 5]
target = 6
print("Brute Force:", count_pairs_brute(nums, target))
print("Optimized:", count_pairs_fast(nums, target))
print("Brute Force Time Complexity: O(n^2)")
print("Optimized Time Complexity: O(n)")