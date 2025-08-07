from dataclasses import dataclass
@dataclass
class Point:
    lat: float
    long: float 
print(Point.__annotations__)
print(Point(1,2))

def locate(latitude: float, longitude: float) -> Point :
        """Find an object in the map by its coordinates"""

print(locate.__annotations__)
Seconds=float
def lunch_task(deley:Seconds):
      ...

#++++++++++++++++++++++
def my_function():
    """hello"""
    return None

d=my_function.__doc__
#print(d)
 #++++++++++++++++++++++
names = ["Ali", "Sara", "Reza", "Niloofar"]
marks1 = [17, 20, 18, 19]
marks2 = [18, 19, 17, 20]
Average=[(num1+num2)/2   for num1,num2 in zip(marks1,marks2)]
scores=[ f"{name}:{score}"  for name,score in zip(names,Average)]
#print(scores)

#numbers = (1, 1, 2, 3, 5, 8, 13, 21)
#interval=slice(None,2)
#print(numbers[interval]==numbers[:3])

from collections.abc import Sequence

class Items(Sequence):
        def __init__(self,*values):
            self._values=list(values)

        def __len__(self):
              return len(self._values)
        
        def __getitem__(self,item):
              return self._values.__getitem__(item)

        
            


      