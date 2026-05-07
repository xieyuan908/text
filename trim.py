#####删除字符串首尾空格。人工写的代码，仍然有可能报错，比如输入数字

def trim(s):
    if not s:
        return s
    start = 0
    end = len(s)
   # print('end =',end)
    while  start < len(s) and s[start] == ' ':
        start +=1
   # print('start=',start)
    while end > start and s[end-1] == ' ':
        end = end -1
    # print('end=',end)
    return s[start:end]


    ### print('trim(\'123456 \') =', repr(trim(123456  )))
print('trim(\'hello  \') =', repr(trim('hello  ')))
print('trim(\'  hello\') =', repr(trim('  hello')))
print('trim(\'  hello  \') =', repr(trim('  hello  ')))
print('trim(\'  hello  world  \') =', repr(trim('  hello  world  ')))
print('trim(\'\') =', repr(trim('')))
print('trim(\'    \') =', repr(trim('    ')))