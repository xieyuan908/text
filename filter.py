#####利用filter()筛选回数。
def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

# 测试代码
print('回数测试:')
test_numbers = list(range(1, 1001)) # 生成1-1000的列表
palindromes = list(filter(is_palindrome, test_numbers))# 筛选出回数
print('1-1000之间的回数:', palindromes[:20], '...' if len(palindromes) > 20 else '')# 打印前20个回数
print('回数数量:', len(palindromes))# 打印回数数量

# 验证几个回数
if is_palindrome(12321) and is_palindrome(909) and not is_palindrome(123):
    print('回数判断测试成功!')
else:
    print('回数判断测试失败!')

output = filter(is_palindrome, range(1, 1000))
print('1~1000:', list(output))
if list(filter(is_palindrome, range(1, 200))) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 22, 33, 44, 55, 66, 77, 88, 99, 101, 111, 121, 131, 141, 151, 161, 171, 181, 191]:
    print('测试成功!')
else:
    print('测试失败!')