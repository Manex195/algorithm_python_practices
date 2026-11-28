def merge_sort(arr):
  if len(arr) <= 1:
    return arr
  
  mid = len(arr) // 2
  
  sorted_left = merge_sort(arr[:mid])
  sorted_right = merge_sort(arr[mid:])

  sorted_arr = merge(sorted_left, sorted_right)
  
  return sorted_arr


def merge(left_arr, right_arr):
  l = 0
  r = 0
  merged_arr = []
  while l < len(left_arr) and r < len(right_arr):
    if left_arr[l] < right_arr[r]:
      merged_arr.append(left_arr[l])
      l += 1
    else:
      merged_arr.append(right_arr[r])
      r += 1
    
    
  if l < len(left_arr): merged_arr.extend(left_arr[l:])
  if r < len(right_arr): merged_arr.extend(right_arr[r:])
  
  return merged_arr
    

arr = [3, 34, 12, 4, 52, 12, 4]

sorted_arr = merge_sort(arr)
print(sorted_arr)

print('done')