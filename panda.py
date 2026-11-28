import pandas as pd

'''e = pd.Series([55,89,12,5,3,90])
print(e)

rank_data=e.rank()
print(rank_data)

rank_data=e.rank(ascending=False)
print(rank_data)
rank_data=e.rank(ascending=True)
print(rank_data)
rank_data=e.rank(method="average")
print(rank_data)
'''


'''data =[35,85,90,95,95,75,65]
x=pd.Series(data)
print(x)
print()
y=x.rank()
print(y)
print()

y=x.rank(ascending=False)
print(y)
print()

y=x.rank(method="max")
print(y)
print()

y=x.rank(method="first")
print(y)
print()

y=x.rank(method="min")
print(y)
print()

y=x.rank(method="average")
print(y)
print()

y=x.rank(method="dense")
print(y)
print()
'''
x=[3,89,45,45,45,99,99,101]
x=pd.Series(x)
print(x)
print()

y=x.rank(ascending=True)
print(y)
print()

y=x.rank(ascending=False)
print(y)
print()

y=x.rank(method='average')
print(y)
print()

y=x.rank(method='min')
print(y)
print()

y=x.rank(method='dense')
print(y)
print()

y=x.rank(method='max')
print(y)
print()













