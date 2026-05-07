###
    利用装饰器实现函数的性能测试(统计运行时间)
    统计运行时间
###
import time
import functools

def metric(fn):
    @functools.wraps(fn) # 保持原函数的元信息（如函数名、文档字符串等）
    def wrapper(*args, **kw):
        start = time.time()  # 记录开始时间
        result = fn(*args, **kw)  # 调用原函数
        end = time.time()  # 记录结束时间
        duration = (end - start) * 1000  # 计算执行时间（毫秒）
        print('%s executed in %s ms' % (fn.__name__, round(duration,3)))
        return result  # 返回函数结果
    return wrapper

# 测试
@metric
def fast(x, y):
    time.sleep(0.0012)
    return x + y

@metric
def slow(x, y, z):
    time.sleep(0.1234)
    return x * y * z

f = fast(11, 22)
s = slow(11, 22, 33)
if f != 33:
    print('测试失败!')
elif s != 7986:
    print('测试失败!')
else:
    print('测试成功!')
    print('fast.__name__ =',fast.__name__)
    print('slow.__name__ =',slow.__name__)
    print(fast.__wrapped__)
    print(slow.__wrapped__)
###利用装饰器实现函数的性能测试(统计运行时间)





###利用装饰器实现函数的调用次数统计
import time

def timer(func):
    count = 0  # 外层函数变量：统计调用次数
    def wrapper(*args, **kwargs):
        nonlocal count  # 🔥 必须声明：修改外层的 count
        count += 1      # 修改变量 → 触发 nonlocal 需求
        start = time.time()
        res = func(*args, **kwargs)
        print(f"第{count}次调用 | 耗时：{time.time()-start:.2f}s") # 打印调用次数和耗时
        return res # 返回函数结果

    return wrapper # 返回装饰后的函数 wrapper

@timer
def test():
    time.sleep(1)

test()
test()
test()
###利用装饰器实现函数的调用次数统计