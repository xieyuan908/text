#####利用生成器实现杨辉三角。
def triangles():
    # 初始化第一行 [1]
    row = [1]
    while True:
        # 生成当前行
        #print('---------------运行前row值------------------',row) # 运行前row值
        yield row
        #print('++++++++++++生成器产生的row值+++++++++++++',row) # 生成器产生的row值
        # 核心算法：计算下一行
        # 原理：[0] + 上一行 + [0]，然后相邻两项相加
       # print('-----前一行，前后都加零再组合-------')
        # print([0] + row, row + [0])
        print([0] + row) # 输出 [0] +  前一行
        print(row + [0]) # 输出 前一行 + [0]
        row = [a + b for a, b in zip([0] + row, row + [0])] 
        
        # zip（）将两上一行前后+0，组成【0】+上一行+上一行+【0】，再将两个list,上下相邻两项组成元组；
        #print('+++++++++++++计算好的下一行row值++++++++++++',row)  # 计算好的下一行row值

# 测试代码：打印前 10 行
if __name__ == '__main__':
    n = 0
    for t in triangles():
        # print()
        print(t,'--')
        print('------------------',t)
        n += 1
        if n == 5:
            break