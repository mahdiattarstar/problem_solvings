# lambda
# a=[(3,2),(6,4),(1,2),(4,8)]
# a.sort(key=lambda x:x[0])
# print(a)

# lambda anf map
lis = [1, 3, 4, 5, 65, 7]
# print(list(map(lambda X:X*2,lis)))

# lambda and map , the new style of if else
lis1 = [10, 4, 3, 2, 65, 67, 87, 90]
# print(list(map(lambda x: 'small' if x<10 else 'big',lis1)))

# lambda filter
lis3 = [11, 14, 44, 99, 5, 43]
# print(list(filter(lambda x:x%2==0,lis3)))

# def first(n):
# num=0
# while (num<n):
#   yield num
# num+=1
#
# for i in first(10):
# print(i)

import os

# print(os.getcwd())# get current directory
#a=os.chdir('C:/my_project/New folder/')# chenge directory
path='C:/Users/user/Documents'
print(os.listdir(path)) #list files in a current directory

# os.mkdir('myfolder') making a new folder
# os.mkdir('folder1/folder2')# creating nester folder
# os.remove('file.txt')
# os.rmdir('new_manage')  # فقط اگر پوشه خالی باشد
# os.removedirs('folder1/folder2')
# os.rename('new_folder', 'new_manage')
# os.path.exists('file.txt') true or false
# os.path.isfile('file.txt') is it a file
# os.path.isdir('file') is it a folder

path = "C:/my_project/New folder"
# print(os.path.basename(path)) # it returns just the last part(new folder)
# print(os.path.dirname(path))# the path
# print(os.path.split(path)) #seprating the path and file path
# print(os.path.join('folder,file.txt')) #creating new path
# print(os.path.abspath('New folder')) # return the whole its path

# print(os.name)    #for windows nt
# print(os.environ)#تمام متغیر های محیطی
# print(os.getenv('HOME'))
# دستورات سیستمی
# os.system('dir')

# for file in os.listdir():
# if file.endswith('.py'):
# print('this is python file' , file)


# path='C:/my_project'
# print(os.listdir(path)

