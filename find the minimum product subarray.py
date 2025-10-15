def max_product_subarrays(nums):
    max_product=0
    min_product=0
    result=nums[0]
    for i in range(len(nums)):
        if nums[i]<0:
            max_product,min_product=min_product,max_product
            max_product=max(nums),max_product*nums[i]
            min_product=min(nums[i],min_product*nums[i])
        result=max(result,max_product)
        return result
nums=[2,3,4,5,6,7,8,1,7]
print("max product subarrays:",max_product_subarrays(nums))