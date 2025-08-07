def matrix(lis):
    n=len(lis)
    for i in range(n//2):
        for j in range(n-i-1):
            temp=lis[i][j]
            lis[i][j]=lis[n-j-1][i]
            lis[n-j-1][i]=lis[n-i-1][n-j-1]
            lis[n-i-1][n-j-1]=lis[j][n-i-1]
            lis[j][n-i-1]=temp
            
matrix_list = [[11, 22, 13],
               [41, 50, 61],
               [72, 84, 99]]
matrix(matrix_list)
for row in matrix_list:
    print(row)

