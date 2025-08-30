from typing import List

def TwoPointers(intArray: List[int]) -> List[int]:
  i = 0
  j = len(intArray) - 1

  while i < j:
    print(intArray[i],"  ",intArray[j])
    i += 1
    j -= 1
  return[intArray[i], intArray[j]]
  


if __name__ == "__main__":
  inputArray =  [1,2,3,4,5,6,7]
  print(TwoPointers(inputArray))