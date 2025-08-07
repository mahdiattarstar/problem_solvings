dic={}
def check_index(doc,user):
    for index,word in enumerate(doc):
        words = word.split()
        for word in words:
            word = word.lower().strip('.,!?"\'')
            if word not in dic:
                dic[word]={index}
            else:
                dic[word].add(index)
    #if user in dic:
    print(dic.get(user.lower(),set()))
  

           

docs = [
    "Python is a powerful language.",
    "I love Python programming.",
    "The language is widely used in data science.",
    "Python can be used in web development as well.",
]
user=16

check_index(docs,user)









