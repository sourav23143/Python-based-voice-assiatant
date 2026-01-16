import tkinter as tk
from PIL import ImageTk,Image
import speech_recognition as sr

# Initialize the GUI window
root = tk.Tk()
root.title("Desktop Assistant")


#img = ImageTk.PhotoImage(Image.open("E:\photoDA1.jpg"))
#panel = Label(root, image=img)
#panel.pack(side='right', fill='both', expand='yes')
#
#userText = StringVar()
#
#userText.set('Your Virtual Assistant')
#userFrame = LabelFrame(root, text='Assistant', font=('Railways', 24, 'bold'))
#userFrame.pack(fill='both', expand='yes')
#
#top = Message(userFrame, textvariable=userText, bg='black', fg='white')
#top.config(font=("Century Gothic", 15, 'bold'))
#top.pack(side='top', fill='both', expand='yes')
#
#
# Create a label to ask the user for their input method
input_method_label = tk.Label(root, text="Please choose your input method:")
input_method_label.pack()

# Create a variable to store the user's input method
input_method = tk.StringVar()

# Create radio buttons for the input method options
text_button = tk.Radiobutton(root, text="Text", variable=input_method, value="text")
text_button.pack()
voice_button = tk.Radiobutton(root, text="Voice", variable=input_method, value="voice")
voice_button.pack()

# Create a function to handle submitting the input method choice
def choose_input_method():
    # Disable the input method buttons
    text_button.config(state=tk.DISABLED)
    voice_button.config(state=tk.DISABLED)

    # Display a label with instructions for the chosen input method
    if input_method.get() == "text":
        input_label_text = "Please type your command:"
    else:
        input_label_text = "Please speak your command into the microphone:"
    input_label = tk.Label(root, text=input_label_text)
    input_label.pack()

    # Create a text box to accept user input
    textbox = tk.Entry(root, width=50)
    textbox.pack()

    # Create a function to process the user's input
    def process_input():
        # Get the user's input from the text box or microphone, depending on the chosen input method
        if input_method.get() == "text":
            user_input = textbox.get()
        else:
            r = sr.Recognizer()
            with sr.Microphone() as source:
                audio = r.listen(source)
            try:
                user_input = r.recognize_google(audio)
                textbox.delete(0, tk.END)
                textbox.insert(0, user_input)
            except:
                pass

        # Process the user's command
        # TODO: Add your own code here to perform the desired actions

    # Create a button to submit the user's command
    submit_button = tk.Button(root, text="Submit", command=process_input)
    submit_button.pack()

# Create a button to submit the input method choice
input_method_button = tk.Button(root, text="Submit", command=choose_input_method)
input_method_button.pack()

# Start the GUI main loop
root.mainloop()