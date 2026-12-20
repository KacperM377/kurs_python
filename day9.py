from bid_icon import gavel

print(gavel)

def highest_bid(bids:dict):
    max_bid=max(bids.values())
    return max_bid

def input_func():
    name=input('What is your name?: ').lower()
    bid=input('What is your bid?: $').lower()
    return name, bid

def continuation(): 
    another_bider=input("Are there other bidders? Type 'yes' or 'no'.\n").lower()
    if another_bider=='yes':
        return True
    else:
        return False
def find_bider(biders:dict,bid:int):
    for bider in biders:
        if biders[bider]==bid:
            return bider

def clear_screen():
    print(50*'\n')

biders={}

while 1:
    name,bid = input_func()
    biders[name]=bid
    if continuation()==False:
        break
    else:
        clear_screen()

winner_bid=highest_bid(biders)
print(f'The winner is {find_bider(biders,winner_bid)} with bid of $',winner_bid)