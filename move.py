L = []
n = 1
while n <=99:
    L.append(n)
    n = n +2
print('L is----' ,L)
print(end='\n')
M = list(range(0,99,2))
print('M is----' ,M)
print(end='\n')
print('L的前十个数' , L[:10])
print(end='\n')
print('M的后五个数',M[-5:])
