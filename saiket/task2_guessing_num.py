from random import randint
import customtkinter   as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("Guess the Number")
app.geometry("400x500")

secret_num = None
tries = 0
game_started = False

def check_guess():
    global tries, secret_num, game_started
    user_input = guess_box.get()
    min_val = min_entry.get()
    max_val = max_entry.get()
    if not game_started:
        if min_val.isdigit() and max_val.isdigit():
            min_val= int(min_val)
            max_val =int(max_val)

            if min_val<max_val:
                secret_num = randint(min_val , max_val)
                game_started= True
                result_label.configure(text =f"Game started! Guess a number between {min_val} and {max_val}.")
            else:
                result_label.configure(text= "Minimum should be less than maximum.")
                return
        else:
            result_label.configure(text="Enter valid numbers for the range.")
            return
    if user_input.isdigit():
        user_input = int(user_input)
        tries += 1
        if user_input == secret_num:
            result_label.configure(text = f"Correct, It was {user_input}. Tries: {tries}")
            again_btn.pack(pady = 10)
        elif user_input < secret_num:
            result_label.configure(text="Too low Try again.")
        else:
            result_label.configure(text =  "Too high Try again.")
    else:
        result_label.configure(text="Please enter a number")

def reset_game():
    global secret_num, tries, game_started
    secret_num = None
    tries = 0
    game_started = False
    result_label.configure(text = "Game restarted. Enter range and make a guess.")
    again_btn.pack_forget()
    guess_box.delete(0,'end')

title_label = ctk.CTkLabel(app, text="Guess the Number Game", font=("Arial",20,"bold"))
title_label.pack(pady=20)

range_label = ctk.CTkLabel(app, text = "Enter your desired number range:", font = ("Arial", 14))
range_label.pack()
min_entry = ctk.CTkEntry(app, placeholder_text = "Min", width = 100)
min_entry.pack(pady = 5)
max_entry = ctk.CTkEntry(app, placeholder_text = "Max", width = 100)
max_entry.pack(pady=5)

guess_box = ctk.CTkEntry(app, placeholder_text="Enter your guess", width = 200)
guess_box.pack(pady = 10)

check_btn = ctk.CTkButton(app, text = "Check", command = check_guess)
check_btn.pack(pady = 10)

result_label = ctk.CTkLabel(app, text = "", font = ("Arial",13))
result_label.pack(pady = 10)

again_btn = ctk.CTkButton(app, text = "Play Again", command = reset_game)

app.mainloop()
