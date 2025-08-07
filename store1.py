
store={}
def add_product():
    global product_name,product_company,product_price,product_model
    product_name=str(input('product name: '))

    product_company=str(input('product company: '))
    product_model=str(input('the model of product: '))
    product_price=int(input('the price of product: '))
    informations={'company':product_company,'models':{'model':product_model,'price':product_price}}
    store[product_name]=informations
    
        
def update():
    name_product=str(input('product name to update: '))
    if name_product in store:
        new_company=str(input('new company name: '))
        new_price=int(input('the new price of product: '))
        new_product_model=str(input('the new model product: '))
        store[name_product]['company']=new_company
        store[name_product]['models']['model']=new_product_model
        store[name_product]['models']['price']=new_price
              
    else:
        print('doesnt exist')

                
def search():
    search=str(input('wich product: '))
    if search in store:
        print(f'{search}')
        print(f'company:{store[search]['company']},model: {store[search]['models']['model']},price :{store[search]['models']['price']}')

             
            
   

def display():
      for key,values in store.items():
        print(f"products: {key}")
        for key, value in values.items() :
           if isinstance(value, dict):  # اگر مقدار یک دیکشنری بود
              print(f"  {key}:")
              for subject, grade in value.items():
                print(f"    {subject}: {grade}")
           else:
            print(f"  {key}: {value}")





while True:
    print('1.add product')
    print('2.update product or price,quantity')
    print('3.search for a product by name')
    print('4.Display all products and their details')
    task=input('choose a number: ')
    if task=='1':
         add_product()
    elif task=='2':
        update()
    elif task=='3':
        search()
    elif task=='4':
        display()
    else:
        quit()