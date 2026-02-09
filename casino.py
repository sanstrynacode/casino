import random
class Player():
    def __init__(self, name):
        self.wallet = 500
        self.name = name
        self.debt = 5000

    

class Casino():
    def __init__(self):
        pass
        
    def ChoHan(self, current_player, bet):
            choice = input("Welcome to Cho-Han🎲. Place your bets on even⚁ or odd⚀.")
            die1 = random.randint(1,6)
            die2 = random.randint(1,6)
            if (choice == 'even' and (die1+die2) % 2 == 0) or (choice == 'odd' and (die1+die2) % 2 != 0):
                current_player.wallet += bet
                print(f"The dealer rolled {die1+die2}🎰. You win!!💰 |New balance: {current_player.wallet}")
            else:
                print(f"Oops! The dealer rolled {die1+die2}😅. You lost.💸")
                current_player.wallet -= bet
            turn = True
            return turn
        
    def RussianRoulette(self, current_player, bet, num):
            
            for i in range(5):
                guess = random.randint(1,6)
                if guess != num:
                    print(f"Dealer rolled {guess}. You are safe✅")
                else:
                    print(f"Dealer rolled {guess}. You lost😵.")
                    current_player.wallet -= bet
                    turn = True
                    return turn          
            current_player.wallet += 5 * bet
            print(f"You survived 5 bullets😰. You win!!🤑 |New balance: {current_player.wallet}")
            turn = True
            return turn
        
    def CoinToss(self, current_player, bet ):
            choice = input("Make your call. 🪙 heads or tails?")
            num = random.randint(1,2)
            try:
                if (num == 1 and choice == 'heads') or (num == 2 and choice == 'tails'):
                    current_player.wallet += bet
                    print(f"Dealer flipped {choice}🪙 !!🎰 |New balance: {current_player.wallet}")
                else :
                    current_player.wallet -= bet
                    print(f"Sorry, dealer flipped opposite🪙. 💸|New balance: {current_player.wallet}")
            except ValueError:
                print("Invalid choice‼️")
            turn = True
            return turn
    
def interest(current_player):
    int (current_player.debt)
    current_player.debt += current_player.debt * 0.1 
    print (f"Your debt to Big Tony is {current_player.debt}.😨 Clock's ticking....⏰🔪")

def pay_debt(amount):
    if amount > current_player.wallet:
        print("🤥You don't have that much balance.")
        turn = False
        return turn
    else:
        
        current_player.debt -= amount
        current_player.wallet -= amount
        print(f"You paid off {amount}🙌. Big Tony is happy.💆‍♂️")
        turn = True
        return turn
        
def save_game(current_player, day_count):
    with open("savefile.txt", "w") as f:
        f.write(f"{current_player.name},"f"{current_player.debt}," f"{current_player.wallet}," f"{day_count}")
    print("Game Saved! Big Tony is watching👀")

print("1.New game🆕")
print("2.Load game💾")
start = int(input("Select: "))


current_player = None
if start == 2:
    try:
        with open("savefile.txt", "r") as f:
            data = f.read().split(",")
            name = data[0]
            current_player = Player(name)
            current_player.debt = int(float(data[1]))
            current_player.wallet = int(data[2])
            day_count = int(data[3])
    except FileNotFoundError:
        print("Couldn't file your file‼️ Starting new game.")
        start = 1
if start == 1:
    day_count = 1
    name = input("Enter your name: ")
    current_player = Player(name)
    

game = True
dealer = Casino()

while game:
    print(f"Day {day_count}☀️")
    choice = int(input("1.Pay Debt😎  |2.Enter Casino🎰  |3.Exit🚪"))
    if choice == 3:
        print("Exiting.......🚶")
        save_game(current_player, day_count)
        game = False
        break
    elif choice == 1:
        amount = int(input(f"You have ${current_player.wallet} in your card💳. Enter your amount: "))
        turn = pay_debt(amount)

    elif choice == 2:
        print("♠️---⚫️🔴Welcome to the Cash-in-o⚫️🔴---♠️")
        print("Which game do you wanna test your luck at? 😉🤞")
        num = int(input("1.Cho Han🎲  |2.Russian Roulette🔫  |3.Coin Toss🪙"))
        print(f"Your Balance🏦: {current_player.wallet}")
        bet = int(input("Bet Amount💲: "))
        if current_player.wallet < bet:
                print("🤥You don't have that much in your wallet🤷")
                turn = False
        else:
            try:
                if num == 4:
                    print("Exiting.....🚶")
                elif num == 1:
                    turn = dealer.ChoHan(current_player, bet)
                elif num == 2:
                    num = int(input("Welcome to Russian Roulette.🔫 Pick your number (1-6)🎲"))
                    turn = dealer.RussianRoulette(current_player, bet, num)
                elif num == 3:
                    turn = dealer.CoinToss(current_player,bet)
            except ValueError:
                print("Invalid Choice‼️")
            if current_player.debt <= 0:
                print("You paid off big tony😎👍. Pleasure doing bizness with you.🤝")
                game = False
                break
        if turn:
            day_count += 1
            interest(current_player)
            input("Press Enter to continue....⬅")
            if day_count == 10:
                print("You failed to pay back.🔫 Big Tony got your head🪦")

                    
                

    

