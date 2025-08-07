inf_product={}
def add_product():
    product=input('the name of product: ')
    quantity=int(input('the amount of product: '))
    price=int(input('the price of product: '))
    inf_product[product]={'quantity':quantity,'price':price}

def update():
    product=input('wich product you wanna update: ')
    if product in inf_product:
        new_amount=int(input('new amount: '))
        new_price=int(input('new price: '))
        inf_product[product]['quantity']=new_amount
        inf_product[product]['price']=new_price
    else:
        print('the product doesnt exist ')
    print(inf_product)

def search():
    product=input('the product: ')
    if product in inf_product:
        print(f'name: {product}: quantity:{inf_product[product]['quantity']},price: {inf_product[product]['price']}')
    else:
        print('the product doesnt exist')

def display():
    for item,val in inf_product.items():
        print(f"product:{item}")
        for inf,amount in val.items():
                 print(f"{inf}: {amount}")
        
    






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


       
