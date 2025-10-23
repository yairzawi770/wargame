import random
from typing import Type


def create_card(rank: str, suite: str)-> str:
    card_A = dict(rank = "A", suite= "S", value= 14)
    card_J = dict(rank = "J", suite= "H", value= 14)
    card_Q = dict(rank = "Q", suite= "C", value= 14)
    card_K = dict(rank = "K", suite= "D", value= 14)
    return rank
print(create_card("Q","S"))

scum_mycard = 0
computer_card = 0
def compare_cards(p1_card: dict, p2_card: dict, scum_mycard=None, scum_computer=None) -> Type[dict]:
    p1_card = int(input("enter a number"))
    p2_card = random.randint(1,14)

    if p1_card > p2_card:
        scum_mycard += 1

    elif p1_card < p2_card:
         scum_computer += 1

    elif p1_card == p2_card:
        scum_computer += 0
        scum_mycard += 0
    return dict

def create_deck() -> list[int]:
    return list

def shuffle(deck: list[dict]) -> list[dict] :
    return list




