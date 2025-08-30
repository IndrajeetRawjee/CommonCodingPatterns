from typing import List

def SlidingWindow(intArray: List[int])-> None:
  i=0
  j=1
  while j < len(intArray):
    print(intArray[i],"  ",intArray[j])
    i += 1
    j +=1


if __name__ == "__main__":
  arr = [1,2,3,4,5,6,7,8,9]
  SlidingWindow(arr)