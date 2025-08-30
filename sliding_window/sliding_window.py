from typing import List
# Sliding window pattern

inputArray =  [1,2,3,4,5,6]

def SlidingWindow(arr : List[int]) -> None:
  i=0
  j=1
  while j < len(arr):
    print(arr[i],arr[j])
    i += 1
    j += 1


if __name__ == "__main__":
    SlidingWindow(inputArray)