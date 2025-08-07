def find_index(text):
    text=text.replace('.','').replace(',','')
    words=text.split()
    words_index=[]

    for i in range (1,len(words)):
        word=words[i]
        print(word)
  
        if word[0].isupper():
        
            words_index.append((word,i+1))
            
    
    if words_index:
     for word,index in words_index:
     
        print(f'{word}:{index}')
    else:
       print('none')

#input=str(input())
#find_index(input)

