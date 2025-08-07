import re
from collections import Counter, defaultdict
from typing import List, Tuple, Dict

class ExtractWord:
    def __init__(self,text):
        self.text=text
        self.result={'frequent_words':list[tuple[str,int]],
                     'group_by_length':{int:[list],
                     'emails':[list]}}
        
    def extract_email(self:str)-> dict[list]:
        pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z]+\.[a-zA-Z]{2,}"
        found_emails=re.findall(pattern,self.text)
        self.result['emails']=found_emails
    
    def frequent_words(self:str)->dict[list[tuple[str,int]]]:
        self.text_with_just_letter=re.findall(r'\w+',self.text)
        whole_letter_with_numbers=Counter(self.text_with_just_letter)
        list_all_especific_words=[]
        list_all_especific_words=[((letter,numbers)) for letter,numbers in whole_letter_with_numbers.items() if numbers > 1]
        
        self.result['frequent_words']=list_all_especific_words
        

    def group_by_lenght(self):
        dict_=defaultdict(list)
        
        [dict_[len(i)].append(i)  for i in self.text_with_just_letter]
        self.result['group_by_length']=dict(dict_)

        return self.result
    

def run_program(text):
    a=ExtractWord(text)
    a.extract_email()
    a.frequent_words()
    print(a.group_by_lenght())


    
                








text = """
Hello world! This is a test. Contact us at test@example.com or admin@site.com.
This test is only a test. A test, test, and another test!
"""
run_program(text)