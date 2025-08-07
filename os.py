import os
import shutil
#how to access to diroctory
#file=os.listdir('C:\\Users\\user\\Desktop\\')
#print(file)
#creating a file
#os.mkdir('C:\\Users\\user\\Desktop\\mahdi')
#creating another file inside a main file
#os.makedirs(('C:\\Users\\user\\Desktop\\mahdi\\soper.txt.'))
#removing a file
#os.remove('C:\\Users\\user\\Desktop\\mahdi')
#removing an empty diroctory
#os.rmdir('C:\\Users\\user\\Desktop\\mahdi')
#how to acess the files
#path = os.path.join('mahdi1','soper.txt')
#print(path) 
#does the file exist or not
#if os.path.exists(('C:\\Users\\user\\Desktop\\mahdi')):
  #  print('yes')
#else:
   # print('no')
#does path show a file or not
#if os.path.isfile('C:\\Users\\user\\Desktop\\myprj\\d.py'):
 #   print('yes')
#else:
 #   print('no')
#does the path show a directory or not
#if os.path.isdir('C:\\Users\\user\\Desktop\\mahdi'):
  #  print('yes')
#else:
   # print('no')
#home_dir = os.getenv('')
#print(home_dir) 
#s=os.putenv('TEMP','')
#print(s)
#print(os.environ['HOME'])
#os.exit()  # اسکریپت را متوقف می‌کند33333333333333333333333

#renaimng a name
#os.rename('','' ) 
#returning the properties 
#s=os.stat('stop_words.py')     
#print(s)               
#--------------------------



#directory = 'C:\\Users\\user\\Desktop'

#for filename in os.listdir(directory):  # لیست کردن همه فایل‌ها در پوشه

  #  file_path = os.path.join(directory, filename)  # ایجاد مسیر کامل برای هر فایل

   # if os.path.isfile(file_path):  # بررسی می‌کنیم که آیا این مسیر یک فایل است
     #   file_name, file_extension = os.path.splitext(filename)  # جدا کردن نام و پسوند
      #  print(file_extension)
       # if file_extension == ".csv":  # بررسی پسوند
          #  print("Text file:", filename)

import sys
#print('script_name:',sys.argv[0]) # the current path [0] in command
#print('Arguments:',sys.argv[1:])# the text in command

#print(sys.stdout.write('hello my dear')) #standard input

#print(sys.stderr.write('this is an error message')) # for error messages
#print(sys.version_info)
#print(sys.version)
#print(sys.path.append('C:/my_project/New folder/myproject'))


#print("Default recursion limit:", sys.getrecursionlimit())
#sys.setrecursionlimit(2000)  # ⚠️ Be careful with this
#print(sys.flags)
#if sys.platform.startswith('win'):
  #  print('windows')

#elif sys.platform.startswith('linux'):
 #   print('linux')

#x=[1,2,3,4,5,67,89]
#print(sys.getsizeof(x))# اندازه‌ی حافظه‌ی لیست x

#print(sys.modules)# همه ماژول‌هایی که تا حالا ایمپورت شدن


#import sys
#users=[]



#users = [
 #   {'name': 'Ali', 'age': '25', 'skill': 'Python'},
 #   {'name': 'Reza', 'age': '30', 'skill': 'C++'}
#]

#users=[ user for user in users if user['name'] !='Ali']
#print(users)

import json

#data={"name":"ali","age":23}
#with open('data.json','w',encoding='utf-8')as f:
   # parsed=json.dumps(data,sort_keys=True)
   # print(json.dumps({"name":"mahdi"},ensure_ascii=False))

#class User:
#def __init__(self,name,age):
  #      self.name=name
   #     self.age=age

  #  def encode_user(obj):
    #    if isinstance(obj,User):
    #        return {"name":obj.name,"age":obj.age}
        
     #   raise TypeError('there is a problem here!')
        

#user=User("ali",28)
#json_str=json.dumps(user,default=User.encode_user)
#print(json_str)

import re
#result=re.match(r'hello','hello mahdi')
#print(result.group())

#result=re.search(r'word','mahdi attarzade word')
#print(result.group())

#names='mahdi,ali,koroush'
#result=re.findall(r'mahi',names)
#print(result)

##text=' i love soccer'
#print(re.sub(r'soccer','programming',text))

#text='one.two:three.four'
#print(re.split(r'[. :\s]',text))

#text='name:mahdi,age:22'
#match=re.search(r'name:(\w+),age:(\d+)',text)
#print(match.group(1))
#print(match.group(2))

#email='mahdiattarzade@gmail.com'
#pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z]+\.[a-zA-Z]{2,}"
#print(re.fullmatch(pattern,email))

#text='mahdi\nali'
#print(re.findall(r'.+',text))

#text='a1 b2 c3'
#for math in re.finditer(r'(\w)(\d)',text):
   # print(f'letter:{math.group(1)} ,digit:{math.group(2)}')


        

#source_root='C:\\Users\\user\\Desktop'

#for root ,dir,files in os.walk(source_root):
   # for file in files:
       # if file.endswith('.txt'):
        #  print(os.path.join(root,file))
from collections import defaultdict
d=['hr@company.com','hello@gmail.com','info@gmail.com','work@company.com','hello@gmail.com','support@outlook.com','sales@yahoo.com'
   ,'info@gmail.com']

du=defaultdict(list)


#for email in d:
     #   user,domain=email.split('@')
       # du[domain].append(email)

#print(du)

import matplotlib.pyplot as plt
from collections import Counter

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 30, 40]
#plt.scatter(x,y)
#plt.plot(x,y)
#plt.bar(x,y)
#plt.title('for test')
#plt.xlabel('x_axis')
#plt.ylabel('y_axis')
#data = [1,2,2,2,3,4,4,5,5,6,6,7,7,8]
#plt.hist(data, bins=5)
#plt.show()
#-----------------------
#labels=['completed','not completed',]
#statuses=['completed','completed','not_completed','completed']
#sizes2=[]

#dict_=dict(Counter(statuses))
#[sizes2.append(value) for key,value in dict_.items()]

    
#plt.pie(sizes2,labels=labels,autopct='%1.1f%%')
#plt.show()

#plt.subplot(1,2,2)
#plt.plot(x,y) # دومین نمودار
#plt.plot(x, y, color='red', linestyle='--', marker='o')
#plt.plot(x, y, label='Line A')
#plt.legend()
#import matplotlib.pyplot as plt

#students = ['Ali', 'Sara', 'Reza', 'Mina']
#grades = [18, 19, 17, 20]

#plt.bar(students, grades, color='green')
#plt.title("Grades of Students")
#plt.xlabel("Students")
#plt.ylabel("Grades")
#plt.ylim(0, 20)
#plt.grid(True, axis='y')
#plt.savefig("grades.png")
#plt.show()
#from itertools import cycle

#for i,item in zip(range(6),cycle(['a','b'])):
 #   print(item)

#from itertools import repeat
#print(list(repeat('Hello', 3)))
from itertools import chain
print(list(chain([1, 2], ['a', 'b'])))
   


