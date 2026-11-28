import math

def min_distance(p1, p2):
  return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def brute_force(points):
  best = float('inf')
  best_pair = None
  for i in range(len(points)):
    for j in range(i + 1, len(points)):
      dist = min_distance(points[i], points[j])
      if dist < best:
        best_pair = (points[i], points[j])
        best = dist
  
  return best, best_pair


def closest_pair(px, py):
  if len(px) <= 3:
    return brute_force(px)

  
  mid = len(px) // 2
  
  # First half and second half of the the points sorted by x-coordinate
  lx = px[:mid]
  rx = px[mid:]
  
  right_half = set(lx)
  ly = []
  ry = []
  
  for p in py:
    if p in right_half:
      ly.append(p)
    else:
      ry.append(p)
      
  l_best, l_pair = closest_pair(lx, ly)
  r_best, r_pair = closest_pair(rx, ry)
  
  
  delta = None
  if l_best < r_best:
    delta = l_best
  else:
    delta = r_best
  
    
  s_best, s_pair = closest_split_pair(px, py, delta)
  
  if l_best < r_best and l_best < s_best:
    print("best left")
    return l_best, l_pair
  elif r_best < l_best and r_best < s_best:
    print("right best")
    return r_best, r_pair
  else:
    print("mid best")
    return s_best, s_pair
  
  

      
      
def closest_split_pair(px, py, delta):
  mid = len(px) // 2
  x_bar = px[mid]
  
  sy = [p for p in py if abs(p[0] - x_bar[0]) < delta]
  
  best = delta
  best_pair = None
  
  l = len(sy)
  for i in range(l - 1):
    for j in range(min(7, l - i)):
      if i == i + j: continue
      dist = min_distance(sy[i], sy[i + j])
      if dist < best:
        best = dist
        best_pair = (sy[i], sy[i + j])
        
  return best, best_pair


if __name__ == "__main__":
  pts = [
    (15, 3), (4, 4), (11, 10), (1, 1),
    (9, 5), (18, 6), (7, 1), (14, 14),
    (2, 8), (10, 5), (8, 9), (17, 11),
    (5, 11), (13, 7), (9, 13), (11, 1),
  ]
  px = sorted(pts, key=lambda p: (p[0], p[1]))
  py = sorted(pts, key=lambda p: (p[1], p[0]))
  min_dist, pair = closest_pair(px, py)
  print(f"Closest pair: {pair} with distance {min_dist:.4f}")