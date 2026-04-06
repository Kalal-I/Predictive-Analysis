import customtkinter as ctk
import pandas as pd
# Set the overall theme and appearance
ctk.set_appearance_mode("System")  # Options: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")
df=pd.read_csv(r"D:\Kavin\College work\sem4_stuff\DV-package\Data_Visualization\Daily Household Transactions.csv") 
 # Options: "blue", "green", "dark-blue"
def preprocess():
    time_lst = []
    for i in range(len(df)):
        val = df.loc[i,"Date"]
        if " " in val:
            x = df.loc[i,"Date"].split(" ")
            df.loc[i,"Date"] = x[0]
            time_lst.append(x[1])
        else:
            time_lst.append(None)
    df["Time"] = time_lst
    df["Date"] = pd.to_datetime(df["Date"],dayfirst=True)
class MyGUI(ctk.CTk):
    lst_to_passed=["Scatter",None,None,None,'Income']

    def __init__(self,df):
        super().__init__()
        self.df=df

        # 1. Setup the Main Window
        self.title("My CustomTkinter App")
        self.geometry("1950x750")

        # 2. Create and Place the Frame (CORRECTED)
        # Dimensions go in the constructor, coordinates go in .place()
        self.main_frame = ctk.CTkFrame(self, width=200, height=1000)
        self.main_frame.place(x=20, y=20)

        # 3. Create and Place the Widgets 
        # Using relx=0.5 and anchor="center" perfectly aligns them in the middle of the frame

        self.title_label = ctk.CTkLabel(self.main_frame, text="Control Panel", font=("Arial", 20, "bold"))
        self.title_label.place(relx=0.5, y=40, anchor="center")

        '''self.btn_hello = ctk.CTkButton(self.main_frame, text="Print Hello", command=self.print_hello)
        self.btn_hello.place(relx=0.5, y=100, anchor="center")

        self.btn_new_window = ctk.CTkButton(self.main_frame, text="Open New Window", command=self.open_new_window, fg_color="teal")
        self.btn_new_window.place(relx=0.5, y=150, anchor="center")
        
        # 4. Create and Place the Dropdown
        self.dropdown_label = ctk.CTkLabel(self.main_frame, text="Select an environment:")
        self.dropdown_label.place(relx=0.5, y=220, anchor="center")
        '''

        #category
        self.category= ctk.CTkComboBox(
            self.main_frame, 
            values=list(self.df['Category'].unique()),
            command=self.dropdown_changed
        )
        self.category.place(relx=0.5, y=260, anchor="center")
        self.category.set("Choose Category")
        self.category.bind("<KeyRelease>", self.filter_list)
        self.category.bind("<FocusIn>", lambda e:self.clear_placeholder(e,0))
        self.category.bind("<FocusOut>", lambda e:self.add_placeholder(e,0))


        #year
        self.year_dropdown=ctk.CTkOptionMenu(self.main_frame,values=list(self.df['Date'].dt.year.astype(str).unique()))
        self.year_dropdown.place(relx=0.5, y=300, anchor='center')
        self.year_dropdown.set("Choose Year")
        self.year_dropdown.bind("<FocusIn>", lambda e:self.clear_placeholder(e,1))
        self.year_dropdown.bind("<FocusOut>", lambda e:self.add_placeholder(e,1))

        #method type
        self.payment_method_dropdown=ctk.CTkOptionMenu(self.main_frame,values=list(self.df['Mode'].unique()))
        self.payment_method_dropdown.place(relx=0.5, y=340, anchor='center')
        self.payment_method_dropdown.set("Choose Cash Type")
        self.payment_method_dropdown.bind("<FocusIn>", lambda e:self.clear_placeholder(e,2))
        self.payment_method_dropdown.bind("<FocusOut>", lambda e:self.add_placeholder(e,2))

        #Scatterplot
        self.scatter_chk_box = ctk.CTkCheckBox(
            self.main_frame, 
            text="Scatter", 
            command=self.scatter_checkbox_clicked # Triggers every time it is checked/unchecked
        )

        self.scatter_chk_box.place(relx=0.5, y=100, anchor="center")
        self.scatter_chk_box.select()

        #Pie plot
        self.pie_chk_box = ctk.CTkCheckBox(
            self.main_frame, 
            text="Pie", 
            command=self.pie_checkbox_clicked # Triggers every time it is checked/unchecked
        )

        self.pie_chk_box.place(relx=0.5, y=130, anchor="center")

        #IN or OUT
        self.in_or_out=ctk.StringVar(value="Income")
        # Button 1
        self.income = ctk.CTkRadioButton(
            master=self.main_frame, 
            text="Income", 
            variable=self.in_or_out, # The shared glue
            value="Income",           # The data this specific button represents
            command=self.radio_clicked
        )
        self.income.place(relx=0.5, y=380, anchor="center")

        # Button 2
        self.expense = ctk.CTkRadioButton(
            master=self.main_frame, 
            text="Expense", 
            variable=self.in_or_out, # The SAME shared glue
            value="Expense",          # Unique data for this button
            command=self.radio_clicked
        )
        self.expense.place(relx=0.5, y=420, anchor="center")

        #Submit Button
        self.all_select_btn=ctk.CTkButton(self.main_frame,text="Generate Graph",command=self.get_all)
        self.all_select_btn.place(relx=0.5,y=590,anchor="center")
    def radio_clicked(self):
        pass
    def get_all(self):
        MyGUI.lst_to_passed[1]=self.category.get()
        MyGUI.lst_to_passed[3]=self.payment_method_dropdown.get()
        MyGUI.lst_to_passed[2]=self.year_dropdown.get()
        MyGUI.lst_to_passed[4]=self.in_or_out.get()
        if(MyGUI.lst_to_passed[0]=="Pie"):
            if(self.category.get()=="None"):
                MyGUI.lst_to_passed[1]="Category"
            elif(self.category.get()=='Choose Category'):
                MyGUI.lst_to_passed[1]=None
            else:
                MyGUI.lst_to_passed[1]=self.category.get()
            if(self.payment_method_dropdown.get()=='None'):
                MyGUI.lst_to_passed[3]="Mode"
            elif(self.payment_method_dropdown.get()=='Choose Cash Type'):
                MyGUI.lst_to_passed[3]=None
            else:
                MyGUI.lst_to_passed[3]=self.payment_method_dropdown.get()
            if(self.year_dropdown.get()=='None'):
                MyGUI.lst_to_passed[2]='Year'
            elif(self.year_dropdown.get()=='Choose Year'):
                MyGUI.lst_to_passed[2]=None
            else:
                MyGUI.lst_to_passed[2]=self.year_dropdown.get()
            MyGUI.lst_to_passed[4]=self.in_or_out.get()
        else:
            if(self.category.get()=='Choose Category'):
                MyGUI.lst_to_passed[1]=None
            else:
                MyGUI.lst_to_passed[1]=self.category.get()
            
            if(self.payment_method_dropdown.get()=='Choose Cash Type'):
                MyGUI.lst_to_passed[3]=None
            else:
                MyGUI.lst_to_passed[3]=self.payment_method_dropdown.get()
            
            if(self.year_dropdown.get()=='Choose Year'):
                MyGUI.lst_to_passed[2]=None
            else:
                MyGUI.lst_to_passed[2]=self.year_dropdown.get()
            MyGUI.lst_to_passed[4]=self.in_or_out.get()
        print(self.lst_to_passed)
    def clear_placeholder(self, event,val):
        # If the box still has the exact placeholder text, delete it so the user can type!
        if(val==0):
            if self.category.get() == "Choose Category":
                self.category.set("")
        if(val==1):
            if(self.year_dropdown.get() == "Choose Year"):
                self.year_dropdown.set("")
        if(val==2):
            if(self.payment_method_dropdown.get() == "Choose Cash Type"):
                self.payment_method_dropdown.set("")

    def add_placeholder(self, event,val):
        # If the user clicks away and left the box completely empty, put the placeholder back
        if(val==0):
            if self.category.get() == "":
                self.category.set("Choose Category")
        if(val==1):
            if(self.year_dropdown.get() == ""):
                self.year_dropdown.set("Choose Year")
        if(val==2):
            if(self.payment_method_dropdown.get() == ""):
                self.payment_method_dropdown.set("Choose Cash Type")
    def filter_list(self,event):
        if event.keysym in ["Up", "Down", "Return"]:
            return
        typed_text = self.category.get().lower()

        # If the box is empty, show the whole massive list
        if typed_text == "":
            filtered_data = list(self.df['Category'].unique())
        else:
            # List comprehension: Keep only items that contain the typed text
            filtered_data = [item for item in list(self.df['Category'].unique()) if typed_text in item.lower()]

        # Update the combobox to only show the matching items!
        self.category.configure(values=filtered_data[:5])

    def disable_feature(self,feat):
        self.all_select_btn.configure(state='Normal')
        if(feat=='Category'):
            self.category.set("None")
            self.category.configure(state="disabled")
            self.year_dropdown.configure(state='normal')
            self.payment_method_dropdown.configure(state='normal')
            self.year_dropdown.set("Choose Year")
            self.payment_method_dropdown.set("Choose Cash Type")
            if(self.year_dropdown.get() == "None"):
                self.year_dropdown.set("Choose Year")
            if(self.payment_method_dropdown.get() == "None"):
                self.payment_method_dropdown.set("Choose Cash Type")
        elif(feat=='Year'):
            self.year_dropdown.set("None")

            self.year_dropdown.configure(state='disabled')
            self.payment_method_dropdown.configure(state='normal')
            self.category.configure(state="normal")
            self.payment_method_dropdown.set("Choose Cash Type")
            self.category.set("Choose Category")
            if(self.payment_method_dropdown.get() == "None"):
                self.payment_method_dropdown.set("Choose Cash Type")
            if self.category.get() == "None":
                self.category.set("Choose Category")
                self.category.bind("<FocusIn>", lambda e:self.clear_placeholder(e,0))
                self.category.bind("<FocusOut>", lambda e:self.add_placeholder(e,0))
        else:

            self.payment_method_dropdown.set("None")
            self.payment_method_dropdown.configure(state='disabled')
            self.category.configure(state="normal")
            self.year_dropdown.configure(state='normal')
            self.category.set("Choose Category")
            self.year_dropdown.set("Choose Year")
            if self.category.get() == "None":
                self.category.set("Choose Category")
                self.category.bind("<FocusIn>", lambda e:self.clear_placeholder(e,0))
                self.category.bind("<FocusOut>", lambda e:self.add_placeholder(e,0))
            if(self.year_dropdown.get() == "None"):
                self.year_dropdown.set("Choose Year")
    def pie_checkbox_clicked(self):
        self.scatter_chk_box.deselect() 
        MyGUI.lst_to_passed[0]='Pie'
        self.feature_for_pie=ctk.CTkOptionMenu(self.main_frame,values=['Category','Year','Payment Mode'],command=self.disable_feature)
        self.feature_for_pie.place(relx=0.5,y=200,anchor='center')
        self.feature_for_pie.set("Enter feature")
        self.all_select_btn.configure(state="disabled")
    def scatter_checkbox_clicked(self):
        self.year_dropdown.configure(state='normal')
        self.payment_method_dropdown.configure(state='normal')
        self.category.configure(state="normal")
        self.payment_method_dropdown.set("Choose Cash Type")
        self.year_dropdown.set("Choose Year")
        self.category.set("Choose Category")
        self.feature_for_pie.destroy()
        # .get() returns 1 if checked, 0 if unchecked
        self.pie_chk_box.deselect()
        MyGUI.lst_to_passed[0]='Scatter'
    # ---n f Actions (Callbacks) ---
    def print_hello(self):
        print("Action: Hello button was clicked!")

    def dropdown_changed(self, selected_value):
        print(f"Action: Dropdown changed to -> {selected_value}")

    def open_new_window(self):
        print("Action: Opening a new secondary window!")

        new_window = ctk.CTkToplevel(self)
        new_window.title("Secondary Window")
        new_window.geometry("250x150")

        # Ensure the new window stays on top of the main window
        new_window.attributes("-topmost", True)

        # Relative positioning keeps these centered even if the user resizes this smaller window
        label = ctk.CTkLabel(new_window, text="I am a new window!")
        label.place(relx=0.5, rely=0.35, anchor="center")

        close_btn = ctk.CTkButton(new_window, text="Close Me", command=new_window.destroy, fg_color="darkred")
        close_btn.place(relx=0.5, rely=0.65, anchor="center")


# Run the application
if __name__ == "__main__":
    preprocess()
    app = MyGUI(df)
    app.mainloop()