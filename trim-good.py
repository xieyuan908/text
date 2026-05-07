#####删除字符串首尾空格。
def trim(s):
    if not s:
        return s
    start = 0
    while start < len(s) and s[start] == ' ':
        start += 1
    end = len(s)
    while end > start and s[end - 1] == ' ':
        end -= 1
    return s[start:end]


print('trim(\'hello  \') =', repr(trim('hello  ')))
print('trim(\'  hello\') =', repr(trim('  hello')))
print('trim(\'  hello  \') =', repr(trim('  hello  ')))
print('trim(\'  hello  world  \') =', repr(trim('  hello  world  ')))
print('trim(\'\') =', repr(trim('')))
print('trim(\'    \') =', repr(trim('    ')))

if trim('hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello') != 'hello':
    print('测试失败!')
elif trim('  hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello  world  ') != 'hello  world':
    print('测试失败!')
elif trim('') != '':
    print('测试失败!')
elif trim('    ') != '':
    print('测试失败!')
else:
    print('trim测试成功!')