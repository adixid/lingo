import tkinter
import random

class Lingo:

    background_colour = "#110F79"
    score = 0
    gameround = 0
    solved = 0

    def __init__(self):
        self.canvas = tkinter.Canvas(width=700, height=800, bg=self.background_colour) 
        self.canvas.pack()
        self.newgame()
        self.canvas.bind_all('<KeyPress>', self.guess)
        self.canvas.bind_all('<space>', self.startnewgame)
        tkinter.mainloop()


    def startnewgame(self, event=None): # when spacebar is pressed
               
        if self.round > 5:
            self.newgame()
        if self.gameround == 11:
            self.finalscreen()
        

    def newgame(self):

        self.spx = 0
        self.spy = 0
        self.counter = 0
        self.myword = [None, None, None, None]
        self.computerword = [None, None, None, None]
        self.banner_letters = ['L', 'I', 'N', 'G', 'O']
        self.border_colour = 'gray'
        self.rectangle_colour = "#0D0D33"
        self.letter_colour = 'white'
        self.correct_pos_colour = 'green'
        self.incorrect_pos_colour = 'orange'
        self.first_letter_colour = "#ADADAD"
        self.newgame_colour = 'yellow'
        self.round = 1
        self.canvas.delete('all')
        self.findword()
        self.taglist = []
        self.board()     
               

    def findword(self): # computer randomly selects a word from a dictionary
        with open(f'w4.txt', 'r') as subor: 
            index = random.randint(1,2126)
            for i, slovo in enumerate(subor): 
                if i == index: 
                    self.word = slovo.rstrip('\n')
        self.word = self.word.upper() 

        # create a list so we can later compare it with our word
        for i, letter in enumerate(self.word):
            self.computerword[i] = letter
        #print(self.word)
        
    def board(self):   
        self.canvas.delete('all')
        # draw initial squares
        spx, spy = 0, 0
        for i in range(5):  # rows / attempts
            for j in range(4):  # letter
                self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 150+spy, fill=self.rectangle_colour)
                spx += 120
            spx = 0
            spy += 120

        # lingo banner
        self.banner()

        # score counter
        self.canvas.create_text(600, 100, text="Score:", font='Arial 14', fill=self.newgame_colour)
        self.canvas.create_text(600, 130, text=self.score, font='Arial 14', fill='orange', tag='myscore')
        
        # game round
        self.gameround += 1
        self.canvas.create_text(600, 170, text="Round:", font='Arial 14', fill=self.newgame_colour)
        self.canvas.create_text(600, 200, text=self.gameround, font='Arial 14', fill='orange')

        # score explained
        self.rules()
        # hiscore
        self.score +=5
        self.hiscore()
        
        for i in range(1, 21):
            self.taglist.append(f'item{i}')
        
        # randomly pick any letter and show in first round
        pos = random.randint(0,3) # pos = 0 to always start round with first letter 
        self.canvas.create_rectangle(50+pos*120, 50, 150+pos*120, 150, fill=self.correct_pos_colour, tag='markfirst')
        self.canvas.create_text(100+pos*120,100, text=self.computerword[pos], font='Arial 60', fill=self.first_letter_colour)
        

    def banner(self):
        spx = 0
        for i in range(5):
            if i%2 == 0:
                self.canvas.create_rectangle(530+spx, 40, 560+spx, 70, width=1, outline='white', fill='white', tag='first')
                self.canvas.create_text(545+spx, 55, text=self.banner_letters[i], font='Arial 14', fill="#110F79", tag='first')
            else:
                self.canvas.create_rectangle(530+spx, 40, 560+spx, 70, width=1, outline='white', tag='first')
                self.canvas.create_text(545+spx, 55, text=self.banner_letters[i], font='Arial 14', fill='white', tag='first')
            spx += 30

    def rules(self):
        self.pointsystem = ['Point system:',
                  'Every round starts',
                  'with +5 points.',
                  'Every wrong attempt',
                  'loses 1 point.',
                  'Every failed round',
                  'loses 1 point.',
                  'Game finishes',
                   'after round 10.',
                  'GOOD LUCK !']
        y = 0
        for i in range(len(self.pointsystem)):
            
            self.canvas.create_text(600, 310+y, text=self.pointsystem[i], font='Arial 12', fill='gray')
            y += 30
        
    def guess(self, event): # enter words / letters

        if event.keysym == "BackSpace": # if we enter a wrong letter, we can correct it using backspace
            if self.counter == 0:
                return
            else:
                self.myword[self.counter] = None
                self.counter -= 1
                self.spx -= 120
                self.canvas.delete('border')
                self.canvas.create_rectangle(50-4+self.spx, 50-4+self.spy, 150+4+self.spx, 150+4+self.spy, outline=self.border_colour, width=1, tag='border')
                self.canvas.delete(self.taglist[self.counter+(self.round-1)*4])
                return
            
        elif not event.char.isalpha():    # only accept letters
            return
        
        elif self.round <=5:
            if self.counter < 4:
                self.canvas.create_text(100+self.spx,100+self.spy, text=event.char.upper(), font='Arial 60', fill=self.letter_colour, tag=self.taglist[self.counter+(self.round-1)*4])
                if self.counter < 3:
                    self.canvas.delete('border')
                    self.canvas.create_rectangle(170-4+self.spx, 50-4+self.spy, 270+4+self.spx, 150+4+self.spy, outline=self.border_colour, width=1, tag='border')
                if self.counter == 3:
                    self.canvas.delete('border')
                    self.canvas.create_rectangle(50-4, 170-4+self.spy, 150+4, 270+4+self.spy, outline=self.border_colour, width=1, tag='border')
                
                self.myword[self.counter] = event.char.upper() # add letter to myword
                self.spx+=120
                self.counter += 1
                if self.counter == 4:
                    self.evaluate()
                    self.round += 1
                    self.counter = 0
                    self.spx = 0
                    self.spy += 120
        else: 
            self.evaluate()

    def evaluate(self): # compare computerword and myword and mark letters if matched

        spy=(self.round-1)*120
        
        if self.round <=5:
            
            if self.myword == self.computerword:    # player wins

                self.hiscore()
                self.solved += 1
                spx = 0
                for i in range(4):
                    self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 150+spy, fill=self.correct_pos_colour)
                    self.canvas.create_text(100+spx,100+spy, text=self.computerword[i], font='Arial 60', fill=self.letter_colour)
                    spx += 120

                self.round=6 # game ends
                self.canvas.create_text(276, 700, text='Congratulations !', font='Arial 40', fill=self.letter_colour)
                self.canvas.delete('border')
                   
            else:   # check and compare all letters
                self.score -= 1
                self.hiscore()
                spx = 0
                for i in range(4):  
                    for j in range(4):
                        if self.myword[i] == self.computerword[j]:
                            if i == j:  # find correct letters in correct position
                                self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 150+spy, fill=self.correct_pos_colour)
                                self.canvas.create_text(100+spx,100+spy, text=self.computerword[i], font='Arial 60', fill=self.letter_colour)
                                
                                # mark found letters in next round
                                if self.round < 5: # do not do this in round 5
                                    self.canvas.create_rectangle(50+spx, 50+120+spy, 150+spx, 150+120+spy, fill=self.correct_pos_colour)
                                    self.canvas.create_text(100+spx,100+120+spy, text=self.computerword[i], font='Arial 60', fill=self.first_letter_colour)

                            else:   # find correct letters in wrong position
                                self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 150+spy, fill=self.incorrect_pos_colour)
                                self.canvas.create_text(100+spx,100+spy, text=self.myword[i], font='Arial 60', fill=self.letter_colour)
                    spx += 120   

                if self.round == 5: # reveal result
                    spx, spy = 0, 625

                    self.canvas.create_rectangle(25, 650, 545, 655, fill=self.incorrect_pos_colour)

                    self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 70+spy, fill=self.incorrect_pos_colour)
                    for i in range(4):
                        self.canvas.create_rectangle(50+spx, 50+spy, 150+spx, 150+spy, fill=self.correct_pos_colour)
                        self.canvas.create_text(100+spx,100+spy, text=self.computerword[i], font='Arial 60', fill=self.letter_colour)
                        spx += 120
                    
                    self.canvas.delete('border')
                    self.score -= 1
                    self.hiscore()
                    self.round = 6

            self.myword = [None, None, None, None]

        # new game option
        if self.round > 5:
            self.canvas.delete('ng')
            if self.gameround < 10:
                self.canvas.create_text(600, 710, text="press 'SPACE'", font='Arial 14', fill=self.newgame_colour, tag='ng')
                self.canvas.create_text(600, 740, text=f'to play round {self.gameround+1}', font='Arial 14', fill=self.newgame_colour, tag='ng')
            else:
                self.canvas.create_text(600, 680, text="--- game over ---", font='Arial 14', fill=self.newgame_colour, tag='ng')
                self.canvas.create_text(600, 710, text="press 'SPACE'", font='Arial 14', fill=self.newgame_colour, tag='ng')
                self.canvas.create_text(600, 740, text="to see results..", font='Arial 14', fill=self.newgame_colour, tag='ng')
        
    def hiscore(self):
        self.canvas.delete('myscore')
        self.canvas.create_text(600, 130, text=self.score, font='Arial 14', fill='orange', tag='myscore')
    
    def bannerbig1(self):
        spx = 0
        for i in range(5):
            if i%2 == 0:
                self.canvas.create_rectangle(100+spx, 50, 200+spx, 150, width=1, outline='white', fill='white', tag='first')
                self.canvas.create_text(150+spx, 100, text=self.banner_letters[i], font='Arial 80', fill=self.background_colour, tag='first')
            else:
                self.canvas.create_rectangle(100+spx, 50, 200+spx, 150, width=1, outline='white',fill=self.background_colour, tag='first')
                self.canvas.create_text(150+spx, 100, text=self.banner_letters[i], font='Arial 80', fill='white', tag='first')
            spx += 100
    
    def bannerbig2(self):
        spx = 0
        for i in range(5):
            if i%2 != 0:
                self.canvas.create_rectangle(100+spx, 50, 200+spx, 150, width=1, outline='white', fill='white', tag='second')
                self.canvas.create_text(150+spx, 100, text=self.banner_letters[i], font='Arial 80', fill=self.background_colour, tag='second')
            else:
                self.canvas.create_rectangle(100+spx, 50, 200+spx, 150, width=1, outline='white', fill=self.background_colour, tag='second')
                self.canvas.create_text(150+spx, 100, text=self.banner_letters[i], font='Arial 80', fill='white', tag='second')
            spx += 100
    
    def animation1(self):
        self.bannerbig1()
        for i in range(25):
            if i%2 == 0:
                self.canvas.delete('first')
                self.bannerbig2()
                self.canvas.after(100)
                self.canvas.update()
            else:
                self.canvas.delete('sesond')
                self.bannerbig1()
                self.canvas.after(100)
                self.canvas.update()
    
    def animation2(self):
        self.bannerbig1()
        for j in range(5):
          spx = 0
          for i in range(5):
              self.canvas.delete('move')
              self.canvas.create_rectangle(100+spx, 50, 200+spx, 150, width=1, outline='white', fill='green', tag='move')
              self.canvas.create_text(150+spx, 100, text=self.banner_letters[i], font='Arial 80', fill='white', tag='move')
              spx += 100
              self.canvas.after(100)
              self.canvas.update()
          for i in range(4, 1, -1):
              self.canvas.delete('move')
              self.canvas.create_rectangle(-100+spx, 50, spx, 150, width=1, outline='white', fill='green', tag='move')
              self.canvas.create_text(-50+spx, 100, text=self.banner_letters[i-1], font='Arial 80', fill='white', tag='move')
              spx -= 100
              self.canvas.after(100)
              self.canvas.update()


    def finalscreen(self):

        self.canvas.delete('all')
            
        self.canvas.create_text(350, 200, text='Game Over', font='Arial 40', fill=self.background_colour)
        self.canvas.create_text(350, 300, text=f'You have got {self.score-5} points', font='Arial 40', fill=self.letter_colour)
        if self.solved <= 9:
            self.canvas.create_text(350, 400, text=f'and solved {self.solved} words.', font='Arial 40', fill=self.letter_colour)
        else:
            self.canvas.create_text(350, 400, text=f'and solved all {self.solved} words!', font='Arial 40', fill=self.letter_colour)
        if self.solved <= 3:
            self.canvas.create_text(350, 600, text=f'Better luck next time.', font='Arial 40', fill=self.letter_colour)
        elif self.solved <= 7:  
            self.canvas.create_text(350, 600, text=f'Well played !', font='Arial 40', fill=self.letter_colour)
        elif self.solved <= 9:
            self.canvas.create_text(350, 600, text=f'Very well played indeed!', font='Arial 40', fill=self.letter_colour)
        else:
            self.canvas.create_text(350, 600, text=f'You are the very best', font='Arial 40', fill=self.letter_colour)
            self.canvas.create_text(350, 700, text=f'LINGO Champion !!!', font='Arial 40', fill=self.letter_colour)
        
        # banner animation
        for i in range(10):
            self.animation1()
            self.animation2()

Lingo()