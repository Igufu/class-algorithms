# Problem: Given two polynomials G(x), F(x) over a field F, check if G(x) === F(x)
# Assume the form (x + 1)(x - 2)(x + 5)..., assume same degree
def naive_expansion(P: tuple, Q: tuple) -> list: 
  degP = len(P) - 1
  degQ = len(Q) - 1
  deg = degP + degQ

  C = [0] * (deg + 1)

  for k in range(0, degP + 1):
    for l in range(0, degQ + 1):
      C[k + l] += P[k] * Q[l]

  for i in range(0, len(C) - 1):
    if C[i] == 1:
      C[i] = ''
    elif C[i] == -1:
      C[i] = '-'
    C[i] = f'{C[i]}x^{deg - i}'
  return C


print(naive_expansion((1, 1), (1, -2)))



  