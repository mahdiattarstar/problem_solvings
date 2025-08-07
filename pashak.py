import matplotlib.pyplot as plt
class Poshak:
    def __init__(self, number):
        self.number = number
            
    def opening_store(self, dic, dic_best_products): 
        global profit, input_num, product_name_sell
     
        # نمایش محصولات و جزئیات آن‌ها
        for key, val in dic.items():
            print(f'product: {key}')
            for sub_key, sub_val in val.items():
                print(f'{sub_key}: {sub_val}')
        print('------------')

        product_name_sell = input('the name of product to buy: ')
        if product_name_sell in dic:
            input_num = int(input('how many do you want to buy: '))
            current_num = dic[product_name_sell]['numbers']  # تعداد فعلی
            if input_num <= current_num:
                dic[product_name_sell]['numbers'] = current_num - input_num  # به‌روزرسانی تعداد
                main_price = dic[product_name_sell]['price']
                price_to_sell = dic[product_name_sell]['price_sell']
                profit = (price_to_sell - main_price) * input_num

                # به‌روزرسانی یا اضافه کردن تعداد محصول فروخته شده در dic_best_products
                if product_name_sell in dic_best_products:
                    dic_best_products[product_name_sell] += input_num
                else:
                    dic_best_products[product_name_sell] = input_num

                # حذف محصول از موجودی در صورت تمام شدن
                if dic[product_name_sell]['numbers'] == 0:
                    del dic[product_name_sell]
            else:
                print("Not enough stock available.")
        else:
            print("Product not found.")

        return dic,dic_best_products  # برگرداندن دیکشنری‌های به‌روزرسانی شده

    def Add_product(self, dic_buy, model, num, price, price_to_sell):
        if model in dic_buy:
            dic_buy[model]['numbers']+=num
        else:
    
            dic_buy[model] = {'numbers': num, 'price': price, 'price_sell': price_to_sell}
        return dic_buy
    
    def profits(self,dic_best):
        category=[]
        value=[]
        for key,val in dic_best.items():
            category.append(key)
            value.append(val)   
        plt.figure(figsize=(8, 5)) 
        plt.bar(category, value, color='skyblue') 
        plt.title('The best products to sell')  # Add a title
        plt.xlabel('Products')       # Label for x-axis
        plt.ylabel('amounts') 
        plt.show()
            
dic_best_products = {}
products_name = {}

# ایجاد یک حلقه برای انتخاب باز یا بسته شدن فروشگاه
while True:
    print('1-opening store')
    print('2-Closing store')
 
    owner_input = input('choose a number: ')
    if owner_input == '1':
         poshak = Poshak(owner_input)
         # فراخوانی تابع و دریافت دیکشنری‌های به‌روزرسانی شده
         products_name, dic_best_products = poshak.opening_store(products_name, dic_best_products)
         print("Updated Inventory:", products_name)
         print("Best Selling Products (Total Sold):", dic_best_products)

    elif owner_input == '2':
        print('1-Add new clothes')
        print('2-Our profit')
        choose_input = input('choose a number: ')
        choose_add = Poshak(choose_input)
        
        if choose_input == '1':
            the_number_of_adding = int(input('how many products do you want to add: '))
            for i in range(the_number_of_adding):
                product_model_input = input('the name of product to add: ')
                product_numbers_input = int(input('how many do you want to add: '))
                product_price_input = int(input('the price of product (buy): '))
                product_price_input_sell = int(input('the price of product (sell): '))
                add_result = choose_add.Add_product(products_name, product_model_input,
                                                    product_numbers_input, product_price_input, product_price_input_sell)
            print("Updated Products:", add_result)

        elif choose_input == '2':
            choose_add.profits(dic_best_products)
