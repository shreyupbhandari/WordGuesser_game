import random
from graphics import *

def secret_word_generator():
    #generating random word without having to store the entire data into a list
    i_random_number=random.randint(1,101)
    i_counter=0
    d_letter_frequency={}
    d_letter_index={}
    f=open("puzzles.txt","r")
    while i_counter!=i_random_number: #reading the words in the file until we hit the random number, and then store it
        data=f.readline()
        i_counter+=1
        if i_counter==i_random_number:
            secret_word=data.strip()
    f.close()
    for i in range(len(secret_word)):
        if secret_word[i].strip() in d_letter_index:
            d_letter_index[secret_word[i].strip()].append(i+1)
        else:
            d_letter_index[secret_word[i].strip()]=[i+1]
            
        if secret_word[i].strip() in d_letter_frequency:
            d_letter_frequency[secret_word[i].strip()]+=1
        else:
            d_letter_frequency[secret_word[i].strip()]=1
    return secret_word,d_letter_frequency,d_letter_index

def window_draw(game_window):
    game_window.setBackground("grey")
    #drawing the lines for text to be shown
    initial_x_coordinate1=50
    initial_x_coordinate2=80
    for i in range(6):
        word_line=Line(Point(initial_x_coordinate1,75),Point(initial_x_coordinate2,75))
        word_line.draw(game_window)
        initial_x_coordinate1+=45
        initial_x_coordinate2+=45
    enter_letter_text=Text(Point(104,200),"Enter a letter:")
    enter_letter_text.setSize(18)
    enter_letter_text.draw(game_window)
    
    submit_button=Rectangle(Point(250,190),Point(300,210))
    submit_text=Text(Point(275,200),"Submit")
    submit_button.draw(game_window)
    submit_text.draw(game_window)
    incorrect_guesses_text=Text(Point(600,180),"Incorrect Guesses")
    incorrect_guesses_text.setSize(18)
    #Incorrect circle drawing
    incorrect_circle_track=[]
    incorrect_guesses_text.draw(game_window)
    incorrect_circle_x_coordinate=475
    for i in range(6):
        incorrect_circle=Circle(Point(incorrect_circle_x_coordinate,225),15)
        incorrect_circle.draw(game_window)
        incorrect_circle_track.append(incorrect_circle)
        incorrect_circle_x_coordinate+=50
    #Letters available drawing
    letters_avaialable_text=Text(Point(103,230),"Letters Available:")
    letters_avaialable_text.setSize(13)
    letters_avaialable_text.draw(game_window)
    #making list to keep track of the text of alphabets drawn as texts
    l_letters_available_draw_record=[]
    alphabet_available_x_coordinate=175
    alphabets = [ 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    for items in alphabets:
        alphabet_available_text=Text(Point(alphabet_available_x_coordinate,230),items)
        alphabet_available_text.draw(game_window)
        l_letters_available_draw_record.append(alphabet_available_text)#storing the alphabets drawin
        alphabet_available_x_coordinate+=10
    playing_game(game_window,l_letters_available_draw_record,incorrect_circle_track)
    
    
def playing_game(game_window,l_letters_available_draw_record,incorrect_circle_track):
    secret_word,d_letter_freq,d_letter_index=secret_word_generator()
    l_letters_available=[]
    d_x_coordinates_for_reveal={}
    x_coordinate=65
    i_incorrect=0
    alphabets = [ 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
        'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    #storing the coordinates of the letters to be revealed on the game based on their indexes
    for i in range(6):
        d_x_coordinates_for_reveal[i+1]=x_coordinate
        x_coordinate+=45
    while i_incorrect!=6 and d_letter_freq!={}:
        letter_entry_box=Entry(Point(200,200),10)
        letter_entry_box.draw(game_window)
        x_coordinate,y_coordinate=get_click_point(game_window)
        while x_coordinate not in range(250,301) or y_coordinate not in range(190,210):
            x_coordinate,y_coordinate=get_click_point(game_window)
        s_guess=letter_entry_box.getText()
        for items in l_letters_available:
            items.undraw()
            
        l_letters_available.clear()
        for items in l_letters_available_draw_record:
            items.undraw()
        #removing the guessed letters from the lists in every attempts  
       
        alphabets.remove(s_guess)
        #drawing the new set of alphabets from the list of removed alphabets
        alphabet_available_x_coordinate=175
        for items in alphabets:
            alphabet_available_text=Text(Point(alphabet_available_x_coordinate,230),items)
            alphabet_available_text.draw(game_window)
            l_letters_available.append(alphabet_available_text)
            alphabet_available_x_coordinate+=10
        if s_guess in secret_word:
            i_letter_freq=d_letter_freq[s_guess]#we need this because letters with frequencies greater than 1 have to
                                                #be printed for n times, where n is the letter's repetition
        
            if i_letter_freq>1:
                for items in d_letter_index[s_guess]:
                    reveal=Text(Point(d_x_coordinates_for_reveal[items],60),s_guess)
                    reveal.setSize(18)
                    reveal.draw(game_window)
            else:
                reveal=Text(Point(d_x_coordinates_for_reveal[d_letter_index[s_guess][0]],60),s_guess)
                reveal.setSize(18)
                reveal.draw(game_window)
            del d_letter_freq[s_guess]#keeping track of what has been guessed
            if d_letter_freq=={}:#therefore, if the removal ends up in an empty dictionary, the player has won the game
                winning_text=Text(Point(200,320),"You Won!")
                winning_text.setFill("Red")
                winning_text.setSize(30)
                winning_text.draw(game_window)
                
        else:
            incorrect_circle_track[i_incorrect].setFill("Red")
            i_incorrect+=1#for the player to have six attempts before they lose
            if i_incorrect==6:
                losing_text=Text(Point(200,320),"You Lost!")
                losing_text.setFill("Red")
                losing_text.setSize(30)
                losing_text.draw(game_window)
        

def get_click_point(game_window):
    get_coordinate=game_window.getMouse()
    x_coordinate=get_coordinate.getX()
    y_coordinate=get_coordinate.getY()
    return x_coordinate,y_coordinate
       
            
def main():
   game_window=GraphWin("Word Guessing Game",800,400)
   window_draw(game_window)


main()

    
        
    
    
    


