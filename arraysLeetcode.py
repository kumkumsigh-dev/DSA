# # 189 Rotate arrays
# we have a arrays [1,2,3,4,5,6],
# K=2 mean rotate time value mean Roatate arrays by given val ue 
nums = [1, 2, 3, 4, 5]
k = 2

def rotate(nums, k: int) -> None:
    n = len(nums)
    for _ in range(k):
        last = nums[-1]
        for i in range(n-1, 0, -1):
            print(nums)
            nums[i] = nums[i-1]
        nums[0] = last
    return nums

print(rotate(nums, k=2))

