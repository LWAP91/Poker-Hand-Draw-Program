
# Poker Hand Draw Program
# Deals 5 cards, allows the user to replace selected cards, and prints the final hand.

import random

# Defining the class that works like a DECK of numbered cards (0..size-1)
class Card:
    def __init__(self, size):
        # store the size
        self.size = size
        # creating a list of card values 0, 1, 2, ..., size-1
        self.card_list = [i for i in range(size)]
        # shuffle the list
        random.shuffle(self.card_list)
        # index of the next card to deal
        self.current_card = 0

    def deal(self):
        # if we already dealt all cards, reshuffle.
        if self.size - self.current_card < 1:
            random.shuffle(self.card_list)
            self.current_card = 0
            print('Reshuffling...!!!')

        # taking the next card and move the pointer.
        card = self.card_list[self.current_card]
        self.current_card += 1
        return card


# Defining the function, deal_hand, that deals 5 cards and returns them as a list.

def deal_hand(deck):
    hand = []
    for _ in range(5):
        hand.append(deck.deal())
    return hand

# Defining the function, draw_phase ,that lets the user select which cards to replace.

def draw_phase(hand, deck):
    print("\nYour current hand:")
    for i, card in enumerate(hand, start=1):
        print(f"{i}: {card}")

    print("\nEnter card numbers to replace (e.g. 1 3 5)")
    print("Press Enter to keep all cards.")
    user_input = input("Your choice: ")

    # If user presses Enter with no input, keep all cards
    if user_input.strip() == "":
        return hand

    # Spliting positions like "1 3 5" into ["1", "3", "5"]
    positions = user_input.split()

    for pos in positions:
        if pos.isdigit():
            pos = int(pos)
            # Only replace valid positions 1–5
            if 1 <= pos <= 5:
                hand[pos - 1] = deck.deal()

    return hand

# Main Program

def main():
    print("The Poker Hand Draw Program!\n")

    # Using the class as a deck of 52 "cards"
    deck = Card(52)

    # Dealing the initial hand
    hand = deal_hand(deck)

    print("Initial hand:")
    for i, card in enumerate(hand, start=1):
        print(f"{i}: {card}")

    # Allowing user to replace cards
    hand = draw_phase(hand, deck)

    # Displaying the final hand
    print("\nFinal hand after the draw:")
    for i, card in enumerate(hand, start=1):
        print(f"{i}: {card}")

    print("\nThank you for playing!")


if __name__ == "__main__":
    main()
