import random


def get_pole():
  res = []
  for i in range(16):
    row=[]
    for b in range(16):
      row.append(0)
    res.append(row)

  for i in range(40):
    rid=random.randint(0,15)
    stor=random.randint(0,15)
    res[rid][stor]="*"

  for x in range(16):
    for y in range(16):
      if res[x][y] != "*":
        if x != 0:
          if res[x-1][y] == "*":
            res[x][y] += 1

        if y != 0:
          if res[x][y-1] == "*":
            res[x][y] += 1

        if x != 0 and y != 0:
          if res[x-1][y-1] == "*":
            res[x][y] += 1

        if x != 15 and y != 0:
          if res[x+1][y-1] == "*":
            res[x][y] += 1

        if x != 15 and y != 15:
          if res[x+1][y+1] == "*":
            res[x][y] += 1

        if x != 0 and y != 15:
          if res[x-1][y+1] == "*":
            res[x][y] += 1
        
        if y != 15:
          if res[x][y+1] == "*":
            res[x][y] += 1

        if x != 15:
          if res[x+1][y] == "*":
            res[x][y] += 1


  return res
print(get_pole())

