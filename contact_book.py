contact={}
def add():
    name=input('name: ')
    number=input('number: ')
    contact[name]=number
    print(f'{name}: {number}')

def update():
    name=input('wich name do you wanna update: ')
    if name in contact.keys():
        new_number=input('choose a new number: ')
        contact[name]=new_number
        print(f'{name} :{new_number}')
    else:
        print('the name doesnt exist')

def search():
    name=input('name:')

    if name in contact.keys():
        print(f'{name}: {contact[name]}')
    else:
        print('the name doesnt exist')

def delete():
    name=input('wich name do you wanna delete: ')
    if name in contact.keys():
        del contact[name]
    else:
        print('the name doesnt exist')

def display():
    for name,number in contact.items():
        print(f'{name}: {number}')
    







print('if you wanna close the contact, press q')

while True:
    print('1.add contact')
    print('2.update contact')
    print('3.search contact')
    print('4.delete contact')
    print('5.display contact')
    task=input('choose a number: ')
    if task=='1':
       add()
    elif task=='2':
        update()
    elif task=='3':
        search()
    elif task=='4':
        delete()
    elif task=='5':
        display()
    else:

        quit()
