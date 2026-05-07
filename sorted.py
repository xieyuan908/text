#####利用sorted()对列表进行排序。
L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]

# 按名字排序
def by_name(t):
    return t[0]  # 返回名字（tuple的第一个元素）

L2 = sorted(L, key=by_name)
print('按名字排序:', L2)

# 按成绩从高到低排序
def by_score(t):
    return -t[1]  # 返回负的成绩，实现降序排序

L3 = sorted(L, key=by_score)
print('按成绩从高到低排序:', L3)


def by_score(t):
    return t[1]  # 返回成绩
L3 = sorted(L, key=by_score, reverse=True)  # 使用reverse参数实现降序排序
print('按成绩从高到低排序（另一种写法）:', L3)