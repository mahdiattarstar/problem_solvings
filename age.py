from datetime import datetime
class Age:
    def __init__(self,history):
        self.history=history
    
    def age(self):
        try:
        
            yer,mou,day=map(int,self.history.split('/'))
            data_time=datetime(yer,mou,day)
            data_time_now=datetime.now()
            main=data_time_now. year - data_time.year
            print(f'your age is: {main}')
        except:
            print('wrong')
        
input_user=input('your age:(yyyy/mm/dd):  ')
if len(input_user)==10 and input_user[4]=='/' and input_user[7]=='/' :
    input_user=Age(input_user)
    input_user.age()
else:
     print('wrong')


















    
    