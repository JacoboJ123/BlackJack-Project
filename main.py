# play black jack

import random

# Variables and lists for the game
# Need to create a txt file for the wins and losses
player_hand = []
dealer_hand = []
wins = 0
losses = 0
player = 1
dealer = 1


# Get a random card from 1-11 (I know there are face values and the Ace card is either 1-11
# but this is my version on BlackJack (will hopefully add that feature in later))
def get_card():
    return random.randint(1, 11)


# Add card values together
def add_card_total(a, b):
    a += int(b)
    return a


# Multiplies the original bet by 2
def bet_win(a):
    a *= 2
    return a


# Get dealer to 17 or above
def dealer_at_17(dealer_total):
    while dealer_total < 17:
        dealer_card = get_card()
        dealer_hand.append(dealer_card)
        dealer_total = add_card_total(dealer_total, dealer_card)
    return dealer_total


# Check if the olayer or the dealer won
def check_total_with_dealer(player_total, dealer_total, player_bet):
    if dealer_total == player_total:
        print(f"No one wins player and dealer totals are equal at: {dealer_total}")
        print(f"PLayer gets money back, total of ${player_bet}")
        quit()
    if player_total > dealer_total:
        print(f"Player wins, player total: {player_total}. Dealer had: {dealer_total}")
        total_won = bet_win(player_bet)
        print(f"Player wins ${total_won}")
        quit()
    if dealer_total > player_total:
        print(f"Player loses, Player total: {player_total}. Dealer had: {dealer_total}")
        print(f"Player lost total of ${player_bet}")
        quit()
    return


# Check if the dealer automatically wins with a 21 (BlackJack)
def check_win_dealer(dealer_total, player_total):
    if dealer_total == 21:
        print("Dealer wins with 21")
        print(f"Player had: {player_total}")
        print(f"Player loses ${player_bet}")
        quit()


# Check if the dealer is over 21
def check_loss_dealer(dealer_total, player_total):
    if dealer_total > 21:
        print("Bust! Player wins")
        print(f"Dealer had: {dealer_total}")
        print(f"Player had: {player_total}")
        total = bet_win(player_bet)
        print(f"Player wins: ${total}")
        quit()


# Check if the player wins with a 21 (BlackJack)
def check_win(player_total, wins):
    if player_total == 21:
        wins += 1
        return True
    return False


# Check if the player losses the hand by going over 21
def check_loss(player_total, losses):
    if player_total > 21:
        losses += 1
        print(f"Bust! You lose you had: {player_total}")
        return True
    return False


# Function to give the player another card and check win/loss
def hit(player_total, player_hand, player_bet):
    card = get_card()
    player_hand.append(card)
    player_total = add_card_total(player_total, card)
    card_display = "  ".join([f"Card {i + 1}: {c}" for i, c in enumerate(player_hand)])
    print(f"Player total: {player_total}\n{card_display}")
    win = check_win(player_total, wins=wins)
    if win is True:
        total = bet_win(player_bet)
        print(f"Player wins ${total}")
        quit()
    lose = check_loss(player_total, losses=losses)
    if lose is True:
        print(f"Player loses ${player_bet}")
        quit()
    return player_total, player_hand


# Check the player cards and dealer cards if the player decides to stand
def stand(player_total, player_bet, dealer_card_1, dealer_card_2):
    print(f"Dealers cards:\nCard 1: {dealer_card_1}\nCard 2: {dealer_card_2}")
    dealer_total = add_card_total(dealer_card_1, dealer_card_2)
    dealer_total = dealer_at_17(dealer_total)
    check_win_dealer(dealer_total, player_total)
    check_loss_dealer(dealer_total, player_total)
    check_total_with_dealer(player_total, dealer_total, player_bet)
    print(f"{dealer_total}")


# Double the bet the player initally bet when its the first two cards
def double_down(player_total, player_hand, player_bet):
    player_bet *= 2
    print(f"Bet doubled to ${player_bet}")
    player_total, player_hand = hit(player_total, player_hand, player_bet)
    stand(player_total, player_bet)
    return player_total, player_hand, player_bet


# Split the cards to play 2 hands at once when the cards are the same face value
# Plays each hand as one then gives the total you win at the end
def split(card_1, card_2, player_total, player_bet):
    total = player_bet * 2
    print(f"\n\nPlaying first hand: {card_1}")
    print(f"Bet: {player_bet}")
    print(f"Total on table is: {total}")
    hand_1 = [card_1, get_card()]
    hand_1_total = add_card_total(card_1, hand_1[1])
    card_display = "  ".join([f"Card {i + 1}: {c}" for i, c in enumerate(hand_1)])
    print(f"Player total: {hand_1_total}\n{card_display}")
    while True:
        action = int(input("1. To hit\n2. To stand\n"))
        if action == 1:
            hand_1_total, hand_1 = hit(hand_1_total, hand_1, player_bet)
        elif action == 2:
            break

    print(f"Playing second hand: {card_2}")
    print(f"Bet {player_bet}")
    print(f"Total on table is: {total}")
    hand_2 = [card_2, get_card()]
    hand_2_total = add_card_total(card_2, hand_2[1])
    card_display = "  ".join([f"Card {i + 1}: {c}" for i, c in enumerate(hand_2)])
    print(f"Player total: {hand_2_total}\n{card_display}")
    while True:
        action = int(input("1. To hit\n2. To stand\n"))
        if action == 1:
            hand_2_total, hand_2 = hit(hand_2_total, hand_2, player_bet)
        elif action == 2:
            break

    stand(hand_1_total, player_bet)
    stand(hand_2_total, player_bet)
    quit()


# Start of the game
player = int(input("Welcome to BlackJack\n1. To play\n2. to quit\n"))
player_bet = int(input("Enter the amount you would like to bet\n"))

# Prompt to determine the next steps in the game
if player == 1:
    dealer_card_1 = get_card()
    dealer_card_2 = get_card()
    dealer_total = add_card_total(dealer_card_1, 0)
    print(f"Dealer total: {dealer_total}\nCard 1: {dealer_card_1}\nCard 2: HIDDEN")
    print(f"Dealer has {dealer_total}")
    print(f"Player Bet ${player_bet}")
    card_1 = get_card()
    card_2 = get_card()
    player_hand.append(card_1)
    player_hand.append(card_2)
    player_total = add_card_total(card_1, card_2)
    print(f"Player total {player_total} \nCard 1: {card_1} Card 2: {card_2}")
    win = check_win(player_total, wins=wins)
    if win is True:
        total = bet_win(player_bet)
        print(f"Player wins: ${total}")
        quit()
    lose = check_loss(player_total, losses=losses)
    if lose is True:
        print(f"Player loses {player_bet}")
        quit()

    # While loop to continue the game until someone losses
    while True:
        if len(player_hand) == 2:
            if card_1 == card_2:
                hit_1 = int(
                    input(
                        "Would you like another card?\n1. To hit\n2. To stand\n3. To double down\n4. To split"
                    )
                )
            else:
                hit_1 = int(
                    input(
                        "Would you like another card?\n1. To hit\n2. To stand\n3. To double down\n"
                    )
                )
        else:
            hit_1 = int(input("Would you like another card?\n1. To hit\n2. To stand\n"))
        if hit_1 == 1:
            player_total, player_hand = hit(player_total, player_hand, player_bet)
        elif hit_1 == 2:
            stand(player_total, player_bet)
        elif hit_1 == 3:
            if len(player_hand) == 2:
                player_total, player_hand, player_bet = double_down(
                    player_total, player_hand, player_bet
                )
            else:
                print("Double down is only available on your first two cards")
        elif hit_1 == 4:
            split(card_1, card_2, player_total, player_bet)
else:
    quit()
