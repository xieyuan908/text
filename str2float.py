#####利用map和reduce编写一个str2float函数,把字符串'123.456'转换成浮点数123.456,正负数通用：
from functools import reduce

def str2float(s):
    if not s:
        raise ValueError('str2float() takes at least 1 argument')
    
    # 处理正负号
    sign = 1
    if s[0] == '-':
        sign = -1   # 负号
        s = s[1:]   # 移除负号
    elif s[0] == '+':
        s = s[1:]   # 移除正号
    
    # 分割整数和小数部分
    if '.' in s:     
        integer_part, decimal_part = s.split('.')   ### 分割整数和小数部分
    else:
        integer_part, decimal_part = s, ''   ### 整数部分
    
    # 计算整数部分
    if integer_part:
        digits = list(map(int, integer_part))   ### 整数部分转换为整数列表
        integer = reduce(lambda x, y: x * 10 + y, digits, 0)   ### 计算整数部分
    else:
        integer = 0
    
    # 计算小数部分
    if decimal_part:
        digits = list(map(int, decimal_part))   ### 小数部分转换为整数列表
        decimal = reduce(lambda x, y: x * 10 + y, digits, 0) / (10 ** len(decimal_part))     ### 计算小数部分
    else:
        decimal = 0
    
    return sign * (integer + decimal)   ### 计算浮点数


print('str2float(\'123.456\') =', str2float('123.456'))
print('str2float(\'-123.456\') =', str2float('-123.456'))
print('str2float(\'+123.456\') =', str2float('+123.456'))
print('str2float(\'123\') =', str2float('123'))
print('str2float(\'0.456\') =', str2float('0.456'))

if abs(str2float('123.456') - 123.456) < 0.00001 and abs(str2float('-123.456') + 123.456) < 0.00001 and abs(str2float('123') - 123) < 0.00001 and abs(str2float('0.456') - 0.456) < 0.00001:
    print('测试成功!')
else:
    print('测试失败!')