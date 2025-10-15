def min_subarray_sum(nums):
    min_sum=nums[0]
    current_sum=nums[0]
    for i in range(1,len(nums)):
       current_sum=min(nums[i],current_sum+nums[i])
       max_sum=min(min_sum,current_sum)
    return min_sum
nums=[2,3,4,5,-5,7,-3,-2,1,4,-6,3]
print("min_subarrays_sum:",min_subarray_sum(nums))