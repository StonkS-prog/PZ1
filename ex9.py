def pr(n):
    if n==1: return '1'
    for i in range(1,n**0.5-1):
        if n%i==0:return 'непростое'
    return 'простое'
