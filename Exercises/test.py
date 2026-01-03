a = input('Input')
#a = int(Input('int '))
n1 = int(input('enter the first number:'))
n2 = int(input('enter the second number:'))
n3 =int(input('enter the third number:'))
sum = n1 + n2 + n3
avg = (n1 + n2 + n3)/3
print('Sum: %s' %sum)
print('Average: %s' %avg)

ran = range(10)
print(ran)
print(list(ran))
ran1 = range(5,10)
print(ran1)
print(list(ran1))
i = 1
c = 0
while(c < 10):
    print(i)
    i = i*2
    c += 1
for i in range (c):
    print(c)
