from flask import Flask,render_template,url_for
from flask import request,session,flash,get_flashed_messages
import time as t
import random as r

app = Flask(__name__,template_folder='templates')

app.secret_key = 'Veryverysecretkey'

@app.route('/')

def homepage():
    return render_template("homepage.html")

@app.route('/to_user_name', methods = ['GET','POST'])

def user_name():
    if request.method == 'POST':
        name = request.form['name']
        session['name'] = name
        return render_template('user_name.html', user = name)
     
    return render_template("user_name.html")

@app.route('/to_mode', methods=['GET','POST'])

def mode():
    
    return render_template("mode.html")



@app.route('/easy_mode', methods=['GET','POST'])

def easy():
    if request.method == 'POST':

        player = request.form.get('choice')
        options = ['stone','paper','scissor']
        com = r.choice(options)

        play = 0
        comp = 0

        def easy_level(player,com,play,comp):
 

            player_list = ['stone','paper','scissor']
            lea = ['quit','qui','qu','q','exit','exi','ex','e']
            
            flash(player.upper() + ' V/S ' + com.upper())

            if player in lea:
                flash('You Leaved The Game')
                quit()

            if player == 'stone' and com == 'paper':
                flash('Computer Wins')
                comp += 1
                play += 0
            
            elif player == 'paper' and com == 'scissor':
                flash('Computer Wins')
                comp += 1
                play += 0

            elif player == 'scissor' and com == 'stone':
                flash('Computer Wins')
                comp += 1
                play += 0
                

            elif player == com:
                flash(' ---DRAW--- ')

            elif player not in player_list:
                flash('For improper activity ONE point is given to computer')
                comp += 1
            
            else:
                flash('You Win')
                play += 1
                comp += 0


        easy_level(player, com, play, comp)

    name = session.get('name', 'PLAYER')
    return render_template("easy_mode.html",user = name)

@app.route('/hard_mode', methods = ['POST','GET'])

def hard():
    return render_template("hard_mode.html")


if __name__ == '__main__':
    app.run(debug=True)