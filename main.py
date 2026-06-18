import tkinter as tk
from Get_Question import quiz_question
from PIL import Image,ImageTk
BACKGROUND_MAIN="#86F7F5"
#________________________TKinter(GUI)_______________________________________________________________________________________________
window=tk.Tk()
window.geometry("600x800")
window.config(bg=BACKGROUND_MAIN)
#__________________________________IMAGES______________________________________
correct_image=Image.open("Correct.png")
correct_image=correct_image.resize((100,100))
wrong_image=Image.open("wrong.png")
wrong_image=wrong_image.resize((100,100))
#____________________________________Tkinter______________________________________________
canvas=tk.Canvas(window,width=500,height=400,bg="white",highlightthickness=0,)
Main_Quiz_Text=canvas.create_text(10,100,text="Place_Holder_Question",font=("Arial", 17, "bold"),fill="blue",anchor="nw",justify="left",width=400)
Score=canvas.create_text(450,20,text="Score : 0/10")
canvas.place(x=50,y=150)

#____________________________correct_ button___________________________________
correct=ImageTk.PhotoImage(correct_image)
right=tk.Button(window,image=correct,highlightthickness=0,bg=BACKGROUND_MAIN)
right.place(x=60,y=620)
# __________________________wrong button____________________________________________________
wrong=ImageTk.PhotoImage(wrong_image)
wrong_button=tk.Button(window,image=wrong,highlightthickness=0,bg=BACKGROUND_MAIN)
wrong_button.place(x=370,y=620)
#_______________________________CLASS USAGE_____________________________________________________________________________________________________
obj1=quiz_question(window,canvas,Main_Quiz_Text,Score,right,wrong_button)
obj1.Getting_Data_api()
obj1.get_question()
obj1.change_to_normal()
#_____________________________Correct Buttons fumction__________________________________________
right.config(command=obj1.Correct_Button)
#___________________________Wrong Button_________________________________________________
wrong_button.config(command=obj1.Wrong_button)


window.mainloop()