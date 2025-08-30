from typing import List

def SlowFastPointer( intArray: List[int] ) -> List[int]:
  i = 0
  j = 0

  while True:
    i = (i + 1) % len(intArray)  # slow moves 1 step
    j = (j + 2) % len(intArray)  # fast moves 2 steps
    print(intArray[i],intArray[j])
    if i == j:  # meeting point (cycle detection)
      print(f"Pointers met at index {i}, value = {intArray[i]}")
      break

  return [intArray[i], intArray[i]]






if __name__ == "__main__":
  intArray = [1,2,3,4,5,6,7,8,9,0]
  SlowFastPointer(intArray)