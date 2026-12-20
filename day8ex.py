def calculate_love_score(name1:str,name2:str):
    names=[''.join(name1.lower()),''.join(name2.lower())]
    love=set('love')
    true=set('true')
    true_score=0
    love_score=0
    for name in names:
        for i in range(0,len(name)):
            if name[i] in true:
                true_score+=1
            if name[i] in love:
                love_score+=1
    print(f'Love Score = {true_score}{love_score}')

calculate_love_score("Kanye West", "Kim Kardashian")