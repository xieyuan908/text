#####获取一组数字的最小，最大数。
def findMinAndMax(L):   ### 获取一组数字的最小，最大数
    if not L:
        return (None, None)
    min_val = max_val = L[0]   ### 初始化最小，最大数为第一个元素
    for num in L:
        if num < min_val:   ### 更新最小数
            min_val = num
        if num > max_val:   ### 更新最大数
            max_val = num
    return (min_val, max_val)   ### 返回最小，最大数


if findMinAndMax([]) != (None, None):   ### 测试空列表
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('findMinAndMax测试成功!')