def fibonacci_series(n: int) -> list[int]:
  if n <= 0:
    return []
  if n == 1:
    return [0]

  series = [0, 1]
  for _ in range(2, n):
    next_num = series[-1] + series[-2]
    series.append(next_num)

  return series

print(fibonacci_series(2))