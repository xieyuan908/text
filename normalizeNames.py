

#####将字符串中的每个单词首字母大写,其余小写。

def normalizeNames(names):
    return list(map(lambda s: s.capitalize(), names))

names = ['adam', 'LISA', 'barT']
result = normalizeNames(names)
print('输入:', names)
print('输出:', result)

if result == ['Adam', 'Lisa', 'Bart']:
    print('名字规范化测试成功!')
else:
    print('名字规范化测试失败!')