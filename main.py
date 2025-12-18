# YOU CAN USE YOUR OWN CSV

from tkinter import *
import pandas as pd
import random
import pygame

pygame.mixer.init()


BACKGROUND_COLOR = "#B1DDC6"
current_card = {}

words_to_learn = {}

try:
    data = pd.read_csv("Data/words_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv("Data/english_pashto_500_words_clean.csv")
    words_to_learn = original_data.to_dict(orient="records")
else:
    words_to_learn = data.to_dict(orient="records")




def next_card():
  global current_card, sleep_timer
  window.after_cancel(sleep_timer)
  current_card = random.choice(words_to_learn)
  canvas.itemconfig(card_title, text='English', fill='black')
  canvas.itemconfig(card_word, text=current_card['English'], fill='black')
  canvas.itemconfig(card_background, image= card_front_image)
  sleep_timer = window.after(3000, func=flip_card)
  pygame.mixer.music.load("voice/Times up.mp3")
  pygame.mixer.music.play()






def flip_card():
  canvas.itemconfig(card_title, text='Pashto', fill ='white')
  canvas.itemconfig(card_word, text=current_card['Pashto'], fill='white')
  canvas.itemconfig(card_background, image=back_card_img)
  window.after(1000)
  pygame.mixer.music.load("voice/Did You Know__ Sound Effect.mp3")
  pygame.mixer.music.play()




def is_known():
    words_to_learn.remove(current_card)
    data = pd.DataFrame(words_to_learn)
    data.to_csv("Data/words_to_learn.csv", index=False)

    next_card()



def wrong_sound():
   wrong_sound = pygame.mixer.Sound("voice/wrong.mp3")
   wrong_sound.play()


def correct_sound():
  correct_sound = pygame.mixer.Sound("voice/correct.mp3")
  correct_sound.play()
#------------------------------------------ UI SETUP-----------------------------------#

window = Tk()
window.title("Flashy")
window.config(padx=20, pady=10, bg=BACKGROUND_COLOR)

sleep_timer = window.after(3000, func=flip_card)

canvas = Canvas(width=800, height=526)
card_front_image = PhotoImage(file='images/card_front.png')
card_background = canvas.create_image(400, 263, image = card_front_image)
back_card_img = PhotoImage(file='images/card_back.png')
card_title = canvas.create_text(400, 150, font=('Ariel', 40, 'italic'))
card_word = canvas.create_text(400, 263,  font=("Ariel", 60, 'bold'))
canvas.config(bg=BACKGROUND_COLOR, bd=0 , highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)


# Cross Button
cross_image = PhotoImage(file='images/wrong.png')
uknown_btn = Button(image=cross_image,bd=0, highlightthickness=0, bg=BACKGROUND_COLOR, command= lambda: [wrong_sound(), is_known()])
uknown_btn.grid(row=1, column=0)

# correct/right button
right_image = PhotoImage(file='images/right.png')
correct_btn = Button(image=right_image,bd=0, highlightthickness=0, bg=BACKGROUND_COLOR, command= lambda: [correct_sound(), is_known()])
correct_btn.grid(row=1, column=1)

next_card()


window.mainloop()
