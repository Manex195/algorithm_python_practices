def sort_countInv(arr):
  if len(arr) <= 1:
    return 0, arr
  
  mid = len(arr) // 2

  left_inv, sorted_left = sort_countInv(arr[:mid])
  right_inv, sorted_right = sort_countInv(arr[mid:])

  split_inv, sorted_arr = merge_splitInv(sorted_left, sorted_right)
  
  return (left_inv + split_inv + right_inv), sorted_arr


def merge_splitInv(left_arr, right_arr):
  l = 0
  r = 0
  inversions = 0
  merge = []
  while l < len(left_arr) and r < len(right_arr):
    if left_arr[l] <= right_arr[r]:
      merge.append(left_arr[l])
      l += 1
    else:
      merge.append(right_arr[r])
      r += 1
      inversions += (len(left_arr) - l)

  merge.extend(left_arr[l:]) 
  merge.extend(right_arr[r:])

  return inversions, merge      


# --- Example Usage ---
if __name__ == "__main__":
    data = [2, 4, 1, 3, 5]
    print("Array:", data)
    
    inversions, sorted_arr = sort_countInv(data)
    print(f"total inversions {inversions} \n sorted array: {sorted_arr}")