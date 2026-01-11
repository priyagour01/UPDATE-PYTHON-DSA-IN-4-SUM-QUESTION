def fourSum_trace(nums, target):
    nums.sort()
    n = len(nums)

    print("\nNums =", nums, " Target =", target)
    print("-" * 40)

    for i in range(n):
        for j in range(i + 1, n):
            left = j + 1
            right = n - 1

            while left < right:
                total = nums[i] + nums[j] + nums[left] + nums[right]

                print(
                    "Checking:",
                    nums[i], nums[j], nums[left], nums[right],
                    "=> Sum =", total
                )

                if total == target:
                    print("MATCH FOUND\n")
                    left += 1
                    right -= 1

                elif total < target:
                    print("Sum chhota hai → left++\n")
                    left += 1

                else:
                    print("Sum bada hai → right--\n")
                    right -= 1


# -------- CASE 1 --------
nums1 = [-2, -1, 0, 0, 1, 2]
target1 = 0
fourSum_trace(nums1, target1)

# -------- CASE 2 --------
nums2 = [2, 2, 2, 2, 2]
target2 = 8
fourSum_trace(nums2, target2)
