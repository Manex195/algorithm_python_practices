def div_num(x, pow):
  return x // pow, x % pow


def katsuba(x, y):
  # base case
  if x < 10 or y < 10:
    return x * y
  
  max_n = max(len(str(x)), len(str(y)))
  mid_n = max_n // 2
  pow_n = 10 ** mid_n
  
  a, b = divmod(x, pow_n)
  c, d = divmod(y, pow_n)

  ac = katsuba(a, c)
  bd = katsuba(b, d)
  abcd = katsuba((a + b), (c + d))

  
  return pow_n * ac + pow_n * (abcd - ac - bd) + bd
  


x = 1000
y = 1000
print(katsuba(x, y))