print('Half Pyramid pattern of starts(*)')
n = int(input("Enter of rows for your Floyd's Triangle "))
num = 1

for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end=' ')
        num = num + 1
    print()