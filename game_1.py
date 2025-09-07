import random

class game:
    def __init__(self, name):
        self.choice = ['sang','kaghaz','ghechi']
        self.name = name
    
    def player_chioce(self):
        while True:
            
            player_chioce = input(f"inter {self.choice}:")
            if (player_chioce.lower()) in (self.choice):
                return player_chioce.lower()
            
            print("meghdar vojood nadarad...")
        
    
    def computer_choice(self):
        return random.choice(self.choice)
        
    def winner(self,player_choice,computer_choice):
        winner = [('sang','ghechi'),('ghechi','kaghaz'),('khaghaz','sang')]
        if player_choice == computer_choice:
            return "mosavii"
        elif (player_choice,computer_choice) in winner:
            return "user is win"
        else:
            return "computer is win"

    def play(self):
        User_choice = self.player_chioce()
        computer_ch = self.computer_choice()
        win = self.winner(User_choice , computer_ch)
        print(f"compuer choice {computer_ch}")
        print(win)
        


game_play = game('ali')
while True:
    game_play.play()
    game_c = input("adame midi(yes/no)??")
        
    if game_c.lower() == 'yes':
        continue
        
    elif game_c.lower() == 'no':
        break
        
    else:
        print("khata")
        break