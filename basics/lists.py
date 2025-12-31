# ===============================
# LISTS (MUTABLE)
# ===============================

nums = [4, 2, 3, 6, 7]
name = ['navin', 'harsh', 'kiran']
mix = ['navin', 4, 3.4]

ls = [nums, name]
# List inside list

ls[0][0]
# Output:
# 4

ls[1][2]
# Output:
# kiran


nums[0]
# Output:
# 4

# nums[5]
# ❌ IndexError: list index out of range

nums[4]
# Output:
# 7

nums[-1]
# Output:
# 7

nums[2:4]
# Output:
# [3, 6]

nums[2:]
# Output:
# [3, 6, 7]


# ===============================
# LIST METHODS
# ===============================

nums.append(8)
# Adds element at end

nums.count(4)
# Output:
# 1

nums.remove(3)
# Removes value 3

nums.insert(1, 5)
# Insert 5 at index 1

nums.pop(3)
# Removes element at index 3

nums.pop()
# Removes last element

del nums[2:4]
# Deletes range

nums.extend([1, 9, 2])
# Extends list

nums[2:4] = [9, 8]
# Replaces values

nums.sort()
# Sort list

min(nums)
# Output:
# smallest value

max(nums)
# Output:
# largest value

sum(nums)
# Output:
# sum of elements