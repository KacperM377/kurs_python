def czy_pierwsza(num):
    pom=0
    for i in range(1,num+1):
        if num%i==0:
            pom+=1
    if pom==2:
        return True
    else:
        return False