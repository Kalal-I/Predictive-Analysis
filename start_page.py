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
from random_forest import RandomForest
from knn import knn
class MyGUI(ctk.CTk): # Changed to CTkToplevel to fix pyimage error
    lst_to_passed = [0]*13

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

       
        check_style = {"text_color": text_white, "fg_color": btn_teal, "hover_color": btn_hover, "font": ("Segoe UI", 14)}
        
        btn_teal = "#287F72"    
        btn_hover = "#1C5A51"    
        text_white = "#FFFFFF"
        panel_bg_color = "#1E232F"
        self.left_panel = ctk.CTkScrollableFrame(
            self, 
            width=200, 
            height=500, 
            label_text="Patient Data Entry",
            fg_color=panel_bg_color 
        )
        self.left_panel.place(x=10, y=110)

        # 2. Dictionaries for grouping and colors
        self.groups = {
            "Personal": ["Age", "Sex (1:M, 0:F)"],
            "Measurements": ["Resting BP", "Cholesterol", "Max Heart Rate"],
            "Symptoms & History": ["Chest Pain (0-3)", "Fasting BS (1/0)", "Exang (1/0)"],
            "Clinical Results": ["Resting ECG", "Oldpeak", "Slope (0-2)", "CA (0-4)", "Thal (0-3)"]
        }

        group_colors = {
            "Personal": "#3B82F6",           
            "Measurements": "#10B981",       
            "Symptoms & History": "#F59E0B",
            "Clinical Results": "#8B5CF6"    
        }

        self.entry_dict = {}

       
        for group_name, feature_list in self.groups.items():
            current_color = group_colors.get(group_name, "#FFFFFF")

            
            group_label = ctk.CTkLabel(
                self.left_panel, 
                text=f"--- {group_name} ---", 
                font=("Arial", 13, "bold"), 
                text_color=current_color
            )
            group_label.pack(pady=(15, 5), padx=10, anchor="w")
            
            for feature in feature_list:
                
                label = ctk.CTkLabel(self.left_panel, text=feature, font=("Arial", 11))
                label.pack(pady=(5, 0), padx=20, anchor="w")
                
                
                entry = ctk.CTkEntry(
                    self.left_panel, 
                    placeholder_text=f"Enter {feature}", 
                    height=28,
                    border_color=current_color, 
                    border_width=1
                )
                entry.pack(pady=(0, 5), padx=20, fill="x")
                
                
                self.entry_dict[feature] = entry

       
        check_style = {
            "text_color": text_white, 
            "fg_color": btn_teal, 
            "hover_color": btn_hover, 
            "font": ("Segoe UI", 14, "bold"),
            "width": 80,
            "height": 35
        }
        pred_btn_style = {
            "fg_color": btn_teal,
            "hover_color": btn_hover,
            "text_color": text_white,
            "font": ("Segoe UI", 14, "bold"),
            "width": 170,
            "height": 40
        }
        
       
        self.default_btn = ctk.CTkButton(self, text="Default", command=self.fill_default, **check_style)
        self.default_btn.place(x=30, y=680)

        self.predict_btn = ctk.CTkButton(self, text="Predict", command=self.prediction, **check_style)
        self.predict_btn.place(x=130, y=680)
        
        self.decision_tree_btn = ctk.CTkButton(self.pred_frame, text="Decision Tree", command = self.decision_tree, **pred_btn_style)
        self.decision_tree_btn.place(relx=0.5, y=150, anchor="center")

        self.log_reg_btn = ctk.CTkButton(self.pred_frame, text="Logistic Regression",command = self.log_regression, **pred_btn_style)
        self.log_reg_btn.place(relx=0.5, y=250, anchor="center")

        self.heatmap_btn = ctk.CTkButton(self.pred_frame, text="Heatmap",command = self.heatmap, **pred_btn_style)
        self.heatmap_btn.place(relx=0.5, y=350, anchor="center")

        self.random_btn = ctk.CTkButton(self.pred_frame, text="Random Forest",command = self.random_forest, **pred_btn_style)
        self.random_btn.place(relx=0.5, y=450, anchor="center")
        # Clear Graph Button
        self.clear_graph_btn = ctk.CTkButton(self, text="Clear Graph", command=self.clear_graph, fg_color="#7F1D1D", hover_color="#991B1B", text_color=text_white, font=("Segoe UI", 14, "bold"))
        self.clear_graph_btn.place(relx=0.5, y=690, anchor="center")

    def get_lst(self):
        MyGUI.lst_to_passed = []
        try:
            for group_name, feature_list in self.groups.items():
                for feature in feature_list:
                    val = self.entry_dict[feature].get()
                    
                    # Convert to float, default to 0.0 if empty
                    float_val = float(val) if val.strip() != "" else 0.0
                    MyGUI.lst_to_passed.append(float_val)
            
            print("Final list to pass:", MyGUI.lst_to_passed)
            MyGUI.lst_to_passed = [
                MyGUI.lst_to_passed[0],  # age
                MyGUI.lst_to_passed[1],  # sex
                MyGUI.lst_to_passed[5],  # cp
                MyGUI.lst_to_passed[2],  # trestbps
                MyGUI.lst_to_passed[3],  # chol
                MyGUI.lst_to_passed[6],  # fbs
                MyGUI.lst_to_passed[8],  # restecg
                MyGUI.lst_to_passed[4],  # thalach
                MyGUI.lst_to_passed[7],  # exang
                MyGUI.lst_to_passed[9],  # oldpeak
                MyGUI.lst_to_passed[10], # slope
                MyGUI.lst_to_passed[11], # ca
                MyGUI.lst_to_passed[12]  # thal
            ]
            return MyGUI.lst_to_passed
           
            
        except ValueError:
            print("Error: Invalid input. Please ensure all entries are numbers.")

        #self.attributes("-topmost", True)
        #self.focus_force()
    def clear_graph(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        self.label = ctk.CTkLabel(self.plot_frame, text="Click the options to view the plot.", font=("Segoe UI", 14))
        self.label.place(relx=0.5, rely=0.5, anchor="center")
    def fill_default(self):
        
        normal_values_list = [45, 1, 120, 200, 150, 0, 0, 0, 1, 0.0, 2, 0, 2]
        
        count = 0
        for group, feature_list in self.groups.items():
            for feature in feature_list:
                self.entry_dict[feature].delete(0, "end")
                self.entry_dict[feature].insert(0, str(normal_values_list[count]))
                count += 1
    def random_forest(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        new_df = new_df.drop_duplicates().dropna()
        obj = RandomForest(new_df)
        obj.show_graph(self.plot_frame)
    def decision_tree(self):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        new_df = new_df.drop_duplicates().dropna()
        obj = DecisionTree(new_df)
        obj.show_graph(self.plot_frame)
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
    def prediction(self):
        self.get_lst()
        main_lst = MyGUI.lst_to_passed
        print(main_lst)
        
        new_df = pd.read_csv(r"Predictive-Analysis\heart.csv")
        new_df = new_df.drop_duplicates().dropna()
        obj = DecisionTree(new_df)
        dec = tuple(obj.predict(main_lst))
        obj2 = RandomForest(new_df)
        ran = tuple(obj2.predict(main_lst))
        obj3 = log_reg(new_df)
        log = tuple(obj3.get_lr_result(main_lst))
        obj4 = knn(new_df)
        knn_val = tuple(obj4.predict_knn(main_lst))
        results = {
            "Decision Tree": dec,
            "Logistic Regression": log,
            "KNN": knn_val,
            "Random Forest": ran
        }
        print(results)
        self.show_predictions(results)


    def show_predictions(self, results):
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        container = ctk.CTkScrollableFrame(
            self.plot_frame,
            fg_color="#0F172A",
            corner_radius=10
        )
        container.pack(fill="both", expand=True, padx=10, pady=10)

        title = ctk.CTkLabel(
            container,
            text="Heart Disease Risk Analysis",
            font=("Segoe UI", 22, "bold"),
            text_color="#E2E8F0"
        )
        title.pack(pady=(10,20))

        for model_name, (risk, acc) in results.items():
            card = ctk.CTkFrame(
                container,
                fg_color="#1E293B",
                corner_radius=12
            )
            card.pack(fill="x", padx=10, pady=10)

            name = ctk.CTkLabel(
                card,
                text=model_name,
                font=("Segoe UI", 16, "bold"),
                text_color="#38BDF8"
            )
            name.pack(anchor="w", padx=15, pady=(10,5))

            risk_label = ctk.CTkLabel(
                card,
                text=f"Risk: {risk:.2f}%",
                font=("Segoe UI", 18, "bold"),
                text_color="#F87171" if risk > 50 else "#34D399"
            )
            risk_label.pack(anchor="w", padx=15)

            progress = ctk.CTkProgressBar(
                card,
                width=300,
                progress_color="#EF4444" if risk > 50 else "#10B981"
            )
            progress.set(risk/100)
            progress.pack(padx=15, pady=8)

            acc_label = ctk.CTkLabel(
                card,
                text=f"Model Accuracy: {acc:.2f}",
                font=("Segoe UI", 12),
                text_color="#94A3B8"
            )
            acc_label.pack(anchor="w", padx=15, pady=(0,10))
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