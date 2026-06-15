from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.ht()
        self.penup()
        self.goto(0,270)
        self.score_count=0
        self.pencolor("white")
        self.write(f"Score : {self.score_count}",move=False,align="center",font=('Arial', 20, 'bold'))

    def game_over(self):
        self.goto(0,0)
        self.write("Game Over",move=False,align="center",font=('Arial', 20, 'bold'))

    def rewrite(self):
        self.score_count += 1
        self.clear()
        self.write(f"Score : {self.score_count}", move=False, align="center", font=('Arial', 20, 'bold'))