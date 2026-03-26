nums = [1, 2, 3]
for i in nums:
    nums.append(i * 2)
    if len(nums) > 6:
        break
    print(nums)