class School:
    def __init__(self,number):
        self.number=number
    
    def amount_wheigh(self,wheight):
        avarage_w=sum(wheight)/ len (wheight)if wheight else 0
        return avarage_w
        

    def amount_height(self,height):
        avarage_h=sum (height)/ len(height) if height else 0
        return avarage_h
      

    def amount_age(self,age):
        avarage_a=sum(age)/len(age) if age else 0
        return avarage_a
        
dic={}
classes=['A','B']
for i in classes:
    student=School(float(input('the number of class: ')))
    dic[i]={'wheigh':student.amount_wheigh(list(map(float,input().split()))),
            'height':student.amount_height(list(map(float,input().split()))),
             'age':student.amount_age(list(map(float,input().split())))}   
for key,va in dic.items():
    for val in va.values():
        print(val)

max_height=max(dic['A']['height'],dic['B']['height'])
if max in dic['A']:
    print('A')
elif max in dic['B']:
    print('B')

elif not max_height:
    min1=min(dic['A']['height'],dic['B']['height'])
    if min in dic['A']:
        print('A')
    else:
        print('B')
else:
    print('the same')



    


    








    





        