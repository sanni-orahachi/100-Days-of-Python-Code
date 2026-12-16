from flask import Flask
import random

app = Flask(__name__)


def create_random():
    random_number = random.randint(0, 9)
    return random_number


generated_number = create_random()


@app.route("/")
def hello_world():
    return "<h1 style='text-align: center'>Guess a number between 0 and 9</h1>"\
           "<p>You can do it!</p>"\
           "<img src= 'https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif'>"


@app.route("/<int:number>")
def answer(number):
    user_guess = number

    if user_guess > generated_number:
        return ("<h1 style='text-align: center; color: red;'>Too High, Try Again!</h1>" 
                "<img src= 'https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExbjJlZWVuODdvMHFzbGI3bHhmbWw0d2M3NnN4NDB"
                "meDFibnFvdTZzbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/7dL7IEkDf0NwBGMIvx/giphy.webp'>")
    elif user_guess < generated_number:
        return ("<h1 style='text-align: center; color: orange;'>Too Low, Try Again!</h1>" 
                "<img src= 'https://media3.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3YWo4bWFzYmF3dWM5eTJsaXFxb2R1a3BoaDlpbWNrO"
                "XdoeGk5bnMwcSZlcD12MV9naWZzX3NlYXJjaCZjdD1n/BJEGePnDfDemfw7SQV/200.webp'>")
    elif user_guess == generated_number:
        return ("<h1 style='text-align: center; color: green;'>You found me!</h1>" 
                "<img src= 'https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExbjJlZWVuODdvMHFzbGI3bHhmbWw0d2M3NnN4NDB"
                "meDFibnFvdTZzbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/iIAWchBzWfTt4u61FP/200.webp'>")


if __name__ == "__main__":
    app.run(debug=True)
