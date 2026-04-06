import customtkinter as ctk
import pandas as pd
#from testing import Plots
#from predictions import pred_models
from PIL import Image # Ensure this is imported for the background
from decision_tree import DecisionTree
from logistic_regression import log_reg
import seaborn as sns
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
class MyGUI(ctk.CTk): # Changed to CTkToplevel to fix pyimage error
    lst_to_passed = ["Scatter", None, None, None, 'Income', None]

    def preprocess(self):
        time_lst = []
        for i in range(len(self.df)):
            val = self.df.loc[i, "Date"]
            if " " in val:
                x = self.df.loc[i, "Date"].split(" ")
                self.df.loc[i, "Date"] = x[0]
                time_lst.append(x[1])
            else:
                time_lst.append(None)
        self.df["Time"] = time_lst
        self.df["Date"] = pd.to_datetime(self.df["Date"], dayfirst=True)

    def __init__(self, df, master=None): # Added master argument
        super().__init__(master)
        self.df = df
        self.preprocess()
        
        # 1. Setup the Main Window
        self.title("Plots Visualizer")
        self.geometry("1950x750")

        # --- BACKGROUND IMAGE ---
        try:
            # Replace with your actual image path
            self.bg_image_data = Image.open(r"Predictive-Analysis\finance_photo_sec_page.png") 
            self.bg_image = ctk.CTkImage(self.bg_image_data, size=(1280, 750))
            self.bg_label = ctk.CTkLabel(self, text="", image=self.bg_image)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except:
            print("Background image not found, using default colors.")

        # Window Title
        #self.window_title_label = ctk.CTkLabel(self, text="Plots Visualizer", font=("Segoe UI", 40, "bold"), text_color="#F8FAFC", bg_color="transparent")
        #self.window_title_label.place(relx=0.5, y=40, anchor="center")

        # --- SHARED STYLES ---
        frame_bg = "#1E293B"
        btn_teal = "#2B5B61"
        btn_hover = "#38747A"
        text_white = "#F8FAFC"

        # 2. Left Frame (Control Panel)
        self.main_frame = ctk.CTkFrame(self, width=220, height=600, fg_color=frame_bg, corner_radius=12)
        self.main_frame.place(x=20, y=110)
        self.main_frame.pack_propagate(False)

        self.title_label = ctk.CTkLabel(self.main_frame, text="Control Panel", font=("Segoe UI", 20, "bold"), text_color=text_white)
        self.title_label.place(relx=0.5, y=30, anchor="center")

        # 3. Center Frame (Plot Area)
        self.plot_frame = ctk.CTkFrame(self, width=730, height=450, fg_color="#0F172A", border_width=1, border_color=btn_teal)
        self.plot_frame.place(x=270, y=200)
        self.plot_frame.pack_propagate(False)
        self.label = ctk.CTkLabel(self.plot_frame, text="Click the options to view the plot.", font=("Segoe UI", 14), text_color="#94A3B8")
        self.label.place(relx=0.5, rely=0.5, anchor="center")

        # 4. Right Frame (Predictions)
        self.pred_frame = ctk.CTkFrame(self, width=220, height=600, fg_color=frame_bg, corner_radius=12)
        self.pred_frame.place(x=1030, y=110)
        self.pred_frame.pack_propagate(False)
        
        self.pred_title_label = ctk.CTkLabel(self.pred_frame, text="Predictions", font=("Segoe UI", 20, "bold"), text_color=text_white)
        self.pred_title_label.place(relx=0.5, y=30, anchor="center")

        # --- WIDGETS IN CONTROL PANEL ---
        # Checkboxes
        check_style = {"text_color": text_white, "fg_color": btn_teal, "hover_color": btn_hover, "font": ("Segoe UI", 14)}
        
        self.scatter_var = ctk.IntVar()
        self.scatter_chk_box = ctk.CTkCheckBox(self.main_frame, text="Line Plot", variable=self.scatter_var, command=self.scatter_checkbox_clicked, **check_style)
        self.scatter_chk_box.place(relx=0.5, y=90, anchor="center")
        self.scatter_chk_box.select()

        self.pie_chk_box = ctk.CTkCheckBox(self.main_frame, text="Pie", command=self.pie_checkbox_clicked, **check_style)
        self.pie_chk_box.place(relx=0.5, y=125, anchor="center")

        # ComboBox / OptionMenus
        menu_style = {"fg_color": btn_teal, "button_color": "#1D3D41", "button_hover_color": btn_hover, "text_color": text_white, "font": ("Segoe UI", 13), "width": 170}

        lst0 = list(self.df['Category'].unique()) + ["All Categories"]
        self.category = ctk.CTkComboBox(self.main_frame, values=lst0, command=self.dropdown_changed, **menu_style, border_color="#1D3D41")
        self.category.place(relx=0.5, y=260, anchor="center")
        self.category.set("Choose Category")
        self.category.bind("<KeyRelease>", self.filter_list)
        self.category.bind("<FocusIn>", lambda e: self.clear_placeholder(e, 0))
        self.category.bind("<FocusOut>", lambda e: self.add_placeholder(e, 0))

        lst1 = list(self.df['Date'].dt.year.astype(str).unique()) + ["All Years"]
        self.year_dropdown = ctk.CTkOptionMenu(self.main_frame, values=lst1, **menu_style)
        self.year_dropdown.place(relx=0.5, y=305, anchor='center')
        self.year_dropdown.set("Choose Year")

        lst2 = list(self.df['Mode'].unique()) + ["All Modes"]
        self.payment_method_dropdown = ctk.CTkOptionMenu(self.main_frame, values=lst2, **menu_style)
        self.payment_method_dropdown.place(relx=0.5, y=350, anchor='center')
        self.payment_method_dropdown.set("Choose Cash Type")

        # Radio Buttons
        self.in_or_out = ctk.StringVar(value="Income")
        radio_style = {"text_color": text_white, "fg_color": btn_teal, "hover_color": btn_hover, "font": ("Segoe UI", 14)}
        
        self.income = ctk.CTkRadioButton(self.main_frame, text="Income", variable=self.in_or_out, value="Income", command=self.radio_clicked, **radio_style)
        self.income.place(relx=0.5, y=410, anchor="center")

        self.expense = ctk.CTkRadioButton(self.main_frame, text="Expense", variable=self.in_or_out, value="Expense", command=self.radio_clicked, **radio_style)
        self.expense.place(relx=0.5, y=450, anchor="center")

        # Action Buttons
        self.all_select_btn = ctk.CTkButton(self.main_frame, text="Generate Graph", command=self.get_all, fg_color=btn_teal, hover_color=btn_hover, font=("Segoe UI", 14, "bold"), width=170)
        self.all_select_btn.place(relx=0.5, y=520, anchor="center")

        self.reset_all = ctk.CTkButton(self.main_frame, text="Reset All", command=self.scatter_checkbox_clicked, fg_color=btn_teal, hover_color=btn_hover, font=("Segoe UI", 14, "bold"), width=170)
        self.reset_all.place(relx=0.5, y=560, anchor="center")

        # --- PREDICTION BUTTONS ---
        pred_btn_style = {"fg_color": btn_teal, "hover_color": btn_hover, "text_color": text_white, "font": ("Segoe UI", 14, "bold"), "width": 170, "height": 40}
        
        self.decision_tree_btn = ctk.CTkButton(self.pred_frame, text="Decision Tree", command = self.decision_tree, **pred_btn_style)
        self.decision_tree_btn.place(relx=0.5, y=150, anchor="center")

        self.log_reg_btn = ctk.CTkButton(self.pred_frame, text="Logistic Regression",command = self.log_regression, **pred_btn_style)
        self.log_reg_btn.place(relx=0.5, y=250, anchor="center")

        self.heatmap_btn = ctk.CTkButton(self.pred_frame, text="Heatmap",command = self.heatmap, **pred_btn_style)
        self.heatmap_btn.place(relx=0.5, y=350, anchor="center")
    
        # Clear Graph Button
        self.clear_graph_btn = ctk.CTkButton(self, text="Clear Graph", command=self.clear_graph, fg_color="#7F1D1D", hover_color="#991B1B", text_color=text_white, font=("Segoe UI", 14, "bold"))
        self.clear_graph_btn.place(relx=0.5, y=690, anchor="center")

        #self.attributes("-topmost", True)
        #self.focus_force()
    # --- ALL YOUR ORIGINAL LOGIC FUNCTIONS BELOW (UNTOUCHED) ---
    def clear_graph(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        self.label = ctk.CTkLabel(self.plot_frame, text="Click the options to view the plot.", font=("Segoe UI", 14))
        self.label.place(relx=0.5, rely=0.5, anchor="center")
    def decision_tree(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        new_df = new_df.drop_duplicates().dropna()
        obj = DecisionTree(new_df,self.plot_frame)
        obj.show_graph()
    def log_regression(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        obj = log_reg(new_df)
        obj.show_graph(self.plot_frame)
    def heatmap(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        obj = log_reg(new_df)
        fig, ax = plt.subplots(figsize=(10,6))

        sns.heatmap(new_df.corr(), annot=True, cmap='coolwarm', ax=ax)

        ax.set_title("Correlation Heatmap")

        canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().grid(row=0, column=0, padx=5, pady=5)
        plt.close(fig)
    def radio_clicked(self):
        pass

    def get_all(self):
        # Your logic here...
        if(MyGUI.lst_to_passed[0]=="Pie"):
            if(self.category.get()=="None"):
                MyGUI.lst_to_passed[1]=None
                MyGUI.lst_to_passed[5]="Category"
            elif(self.category.get()=='Choose Category' or self.category.get()=='All Categories'):
                MyGUI.lst_to_passed[1]=None
            else:
                MyGUI.lst_to_passed[1]=self.category.get()
            if(self.payment_method_dropdown.get()=='None'):
                MyGUI.lst_to_passed[3]=None
                MyGUI.lst_to_passed[5]="Mode"
            elif(self.payment_method_dropdown.get()=='Choose Cash Type' or self.payment_method_dropdown.get()=="All Modes"):
                MyGUI.lst_to_passed[3]=None
            else:
                MyGUI.lst_to_passed[3]=self.payment_method_dropdown.get()
            if(self.year_dropdown.get()=='None'):
                MyGUI.lst_to_passed[2]=None
                MyGUI.lst_to_passed[5]='Year'
            elif(self.year_dropdown.get()=='Choose Year' or self.year_dropdown.get()=="All Years"):
                MyGUI.lst_to_passed[2]=None
            else:
                MyGUI.lst_to_passed[2]=self.year_dropdown.get()
            MyGUI.lst_to_passed[4]=self.in_or_out.get()
        else:
            if(self.category.get()=='Choose Category' or self.category.get()=='All Categories'):
                MyGUI.lst_to_passed[1]=None
            else:
                MyGUI.lst_to_passed[1]=self.category.get()
            
            if(self.payment_method_dropdown.get()=='Choose Cash Type' or self.payment_method_dropdown.get()=="All Modes"):
                MyGUI.lst_to_passed[3]=None
            else:
                MyGUI.lst_to_passed[3]=self.payment_method_dropdown.get()
            
            if(self.year_dropdown.get()=='Choose Year' or self.year_dropdown.get()=="All Years"):
                MyGUI.lst_to_passed[2]=None
            else:
                MyGUI.lst_to_passed[2]=self.year_dropdown.get()
            MyGUI.lst_to_passed[4]=self.in_or_out.get()
            MyGUI.lst_to_passed[5]=None
        print(self.lst_to_passed)
        self.open_plots()

    
    def clear_placeholder(self, event, val):
        if(val==0 and self.category.get() == "Choose Category"): self.category.set("")
        if(val==1 and self.year_dropdown.get() == "Choose Year"): self.year_dropdown.set("")
        if(val==2 and self.payment_method_dropdown.get() == "Choose Cash Type"): self.payment_method_dropdown.set("")

    def add_placeholder(self, event, val):
        if(val==0 and self.category.get() == ""): self.category.set("Choose Category")
        if(val==1 and self.year_dropdown.get() == ""): self.year_dropdown.set("Choose Year")
        if(val==2 and self.payment_method_dropdown.get() == ""): self.payment_method_dropdown.set("Choose Cash Type")

    def filter_list(self, event):
        if event.keysym in ["Up", "Down", "Return"]: return
        typed_text = self.category.get().lower()
        full_list = list(self.df['Category'].unique())
        filtered_data = [item for item in full_list if typed_text in item.lower()] if typed_text else full_list
        self.category.configure(values=filtered_data[:5])

    def disable_feature(self, feat):
        self.all_select_btn.configure(state='normal')
        if(feat=='Category'):
            self.category.set("None"); self.category.configure(state="disabled")
            self.year_dropdown.configure(state='normal'); self.payment_method_dropdown.configure(state='normal')
        elif(feat=='Year'):
            self.year_dropdown.set("None"); self.year_dropdown.configure(state='disabled')
            self.payment_method_dropdown.configure(state='normal'); self.category.configure(state="normal")
        else:
            self.payment_method_dropdown.set("None"); self.payment_method_dropdown.configure(state='disabled')
            self.category.configure(state="normal"); self.year_dropdown.configure(state='normal')

    def pie_checkbox_clicked(self):
        self.scatter_chk_box.deselect() 
        MyGUI.lst_to_passed[0]='Pie'
        self.feature_for_pie=ctk.CTkOptionMenu(self.main_frame,values=['Category','Year','Payment Mode'],command=self.disable_feature, fg_color="#1D3D41")
        self.feature_for_pie.place(relx=0.5,y=200,anchor='center')
        self.feature_for_pie.set("Enter feature")
        self.all_select_btn.configure(state="disabled")

    def scatter_checkbox_clicked(self):
        self.scatter_chk_box.select()
        self.scatter_var.set(1)
        self.year_dropdown.configure(state='normal'); self.payment_method_dropdown.configure(state='normal'); self.category.configure(state="normal")
        self.payment_method_dropdown.set("Choose Cash Type"); self.year_dropdown.set("Choose Year"); self.category.set("Choose Category")
        self.all_select_btn.configure(state='normal')
        if hasattr(self, 'feature_for_pie'): self.feature_for_pie.destroy()
        self.pie_chk_box.deselect()
        MyGUI.lst_to_passed[0]='Scatter'

    def dropdown_changed(self, selected_value):
        print(f"Action: Dropdown changed to -> {selected_value}")
df = pd.read_csv(r"D:\Kavin\College work\sem4_stuff\DV-package\Data_Visualization\Daily Household Transactions.csv")
x = MyGUI(df)
x.mainloop()