import requests
import random
import html
from tkinter import messagebox
import tkinter as tk

class quiz_question:
    def __init__(self,window,canvas,my_text_id,Score_ID,true_button,false_button):
      self.True_Button=true_button
      self.False_Button=false_button
      self.Score_Text=Score_ID
      self.Score_Permanantly=None
      self.main_window=window
      self.Data_in_python=None
      self.Questions={}
      self.Every_Question_Number=[]
      self.current_question_no=None
      self.used_questions=None
      self.Canvas=canvas
      self.ID=my_text_id
      self.Question=None
      self.Score=0
    def Getting_Data_api(self):
      Data_in_json=requests.get("https://opentdb.com/api.php?amount=10&type=boolean")
      self.Data_in_python=Data_in_json.json()
      for Number in range(0,10):
        Question=self.Data_in_python["results"][Number]["question"]
        Question=html.unescape(Question)
        Number=str(Number)
        self.Questions[Number]=Question
        self.Every_Question_Number.append(Number)

    def get_question(self):
       self.True_Button.config(state=tk.NORMAL)
       self.False_Button.config(state=tk.NORMAL)
       self.current_question_no=random.choice(self.Every_Question_Number)
       self.Score_Permanantly=self.used_questions= self.current_question_no
       Final_Text=self.Questions[self.current_question_no]
       return Final_Text




    def change_to_normal(self):
      if len(self.Every_Question_Number)!=0:
        self.Canvas.configure(bg="white")
        self.Question=self.get_question()
        self.Canvas.itemconfig(self.ID,text=self.Question)
      else:
         messagebox.showinfo(title="Congratulations",message=f"You Have scored {self.Score}/10 closing app ")
         self.main_window.destroy()

    def Correct_Button(self):
      self.Canvas.itemconfig(self.ID,text=self.Question)
      Tracker="True"
      self.current_question_no=int(self.current_question_no)
      if self.Data_in_python["results"][ self.current_question_no]["correct_answer"]==Tracker:
        self.Canvas.configure(bg="green")
        self.Score=self.Score+1
        self.Score_Permanantly=self.Canvas.itemconfig(self.Score_Text,text=f"Score : {self.Score}/10")
        if self.used_questions in self.Every_Question_Number:
          self.Every_Question_Number.remove(self.used_questions)
          del self.Questions[self.used_questions]
        self.True_Button.config(state=tk.DISABLED)
        self.False_Button.config(state=tk.DISABLED)
        self.Canvas.after(3000,self.change_to_normal)

      else:
        self.Canvas.configure(bg="red")
        self.Score_Permanantly=self.Canvas.itemconfig(self.Score_Text,text=f"Score : {self.Score}/10")
        if self.used_questions in self.Every_Question_Number:
          self.Every_Question_Number.remove(self.used_questions)
          del self.Questions[self.used_questions]
        self.True_Button.config(state=tk.DISABLED)
        self.False_Button.config(state=tk.DISABLED)
        self.Canvas.after(3000,self.change_to_normal)

    def Wrong_button(self):
      self.Canvas.itemconfig(self.ID,text=self.Question)
      Tracker="False"
      self.current_question_no = int(self.current_question_no)
      if self.Data_in_python["results"][ self.current_question_no]["correct_answer"]==Tracker:
        self.Canvas.configure(bg="green")
        self.Score=self.Score+1
        self.Score_Permanantly=self.Canvas.itemconfig(self.Score_Text,text=f"Score : {self.Score}/10")
        if self.used_questions in self.Every_Question_Number:
          self.Every_Question_Number.remove(self.used_questions)
          del self.Questions[self.used_questions]
        self.True_Button.config(state=tk.DISABLED)
        self.False_Button.config(state=tk.DISABLED)
        self.Canvas.after(3000,self.change_to_normal)
      else:
        self.Canvas.configure(bg="red")
        self.Score_Permanantly=self.Canvas.itemconfig(self.Score_Text,text=f"Score : {self.Score}/10")
        if self.used_questions in self.Every_Question_Number:
          self.Every_Question_Number.remove(self.used_questions)
          del self.Questions[self.used_questions]
        self.True_Button.config(state=tk.DISABLED)
        self.False_Button.config(state=tk.DISABLED)
        self.Canvas.after(3000,self.change_to_normal)