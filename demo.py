def passed_exam():
    counter=0
    lisf=[]
    lism=[]

    number=int(input('how muney passed the exam: '))
    while counter!= number:
       informaton= input("Enter gender, name, and language separated by point: ").split('.')
       informaton[1]=informaton[1].capitalize()
       counter+=1
       if informaton[0]=='f':
        lisf.append(informaton)
       elif informaton[0]=='m':
        lism.append(informaton)
    slisf=sorted(lisf,key=lambda x:x[1])
    slism=sorted(lism,key=lambda y:y[1])
    for i in slisf:
        print(' '.join(i))
    
    for j in slism:
        print(' '.join(j))
#passed_exam()

import matplotlib.pyplot as plt

# Sample data
categories = ['Category A', 'Category B', 'Category C', 'Category D']
values = [23, 45, 56, 78]

# Create a bar chart
plt.figure(figsize=(8, 5))  # Optional: set figure size
plt.bar(categories, values, color='skyblue')  # Create bars

# Customize the chart
plt.title('Sample Bar Chart')  # Add a title
plt.xlabel('Categories')       # Label for x-axis
plt.ylabel('Values')           # Label for y-axis

# Show the chart
plt.show()
       
    




       

      
      
     
    



    


    
    

    



  