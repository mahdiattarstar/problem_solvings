import collections
from random import choice

Card = collections.namedtuple('Card', ['rank', 'suit'])


class FrenchDeck:
    ranks = [str(n) for n in range(2, 11)] + list('JQKA')
    suits = 'پیک خشت گشنیز دل'.split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits
        for rank in self.ranks]

    def __len__(self):
        return len(self._cards)
    
    def __getitem__(self, position):
        return self._cards[position]


p=FrenchDeck()
#print(len(p))
#print(p[1])
#print(choice(p))
#print(p[:10])
#print(p[12::13])
#for card in reversed(p):
   # print(card)


suit_values = dict(پیک=3, خشت=2, گشنیز=1, دل=0)


def spades_high(card):
    rank_value = FrenchDeck.ranks.index(card.rank)
  
    return rank_value * len(suit_values) + suit_values[card.suit]

#for card in sorted(p,key=spades_high):
  #  print(card)




#for card in sorted(deck, key=spades_high): # doctest: +ELLIPSIS
#print(card)


#from collections import namedtuple

#students=namedtuple('Students',['name','score'])
#s=students('mahdi',20)
#print(s.name)
#    ("Reza", 18, 17),
##    ("Niloofar", 19, 18)
#]

#avarage=[(name,(score1+score2)/2) for name, score1,score2 in students]#with list comprehension and packing and unpacking 
#@print(avarage)
#for name,avg in avarage:
   # if avg>18:
      #  print(name)



def greet(name:str)->str:
    return 'heelo'+name

greet('good')
from collections.abc import Iterable
import logging

#logger = logging.getLogger(__name__)
#def broadcast_notification( message: str,  relevant_user_emails: list[str]):
#   for email in relevant_user_emails:
       #  print(f"Sending {message!r} to {email!r}")


#broadcast_notification("welcome", ["user1@domain.com"])
#students = {
 #   "Ali":     ["Math", "English", "Physics"],
  #  "Sara":    ["English", "Math", "Physics"],
  ##  "Reza":    ["Biology", "Chemistry"],
 #   "Niloofar":["Chemistry", "Biology"],
#    "Amir":    ["Math", "English", "Physics"],
 #   "Maryam":  ["Art"],
#}

#groups={}
#for name,lesson in students.items():
 #   key=frozenset(lesson)
  #  if key not in groups:
  ##      groups[key]=[]
  #  groups[key].append(name)

#print(len(groups))

#for i ,(key,members) in   enumerate (groups.items(),1):
  #  print(f' گروه{i} {members}  درس ها {set(key)}')

import math
class Vector:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __repr__(self):
        return f'Vector({self.x!r},{self.y!r})'
    
    def __abs__(self):
        return math.hypot(self.x,self.y)
    
    def __bool__(self):
        return bool(self.x or self.y)
       
    
    def __add__(self,other):
        x=self.x+ other.x
        y=self.y + other.y
        
        return Vector(x,y)

    def __mul__(self):
        return Vector(self.x.scalar, self.y.scalar)
    
    def __len__(self):
        return 0
    
a=Vector(0,0)
print(bool(a))



        

        















