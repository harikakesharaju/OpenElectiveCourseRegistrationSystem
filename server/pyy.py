# import pandas as pd
# import tkinter.messagebox
# import customtkinter
# from tkinter import filedialog
# import sys
# print(sys.executable)


# #setting default appearence as 'SYSTEM' and buttons colour to 'BLUE'
# customtkinter.set_appearance_mode("System")
# customtkinter.set_default_color_theme("blue")

# global title
# title = "Open Elective Subject Allotement System.exe"
# class EXIT(customtkinter.CTk):
#         #exiting window
#         def __init__(self, op_path):
#                 self._op_path=op_path
#                 super().__init__()
        
#                 self.title(title)
#                 self.geometry(f'{800}x{300}')
#                 self.resizable(0,0)

#                 self.grid_columnconfigure((0,2), weight=0)
#                 self.grid_columnconfigure((1), weight=1)
#                 self.grid_rowconfigure((0, 1, 2, 3, 4), weight=0)
        
#                 self.instruct1=customtkinter.CTkLabel(self, text="Process Done", font=customtkinter.CTkFont(size=20, weight="bold"))
#                 self.instruct1.grid(row=1, column=1, sticky='nsew', pady=25)
        
#                 self.instruct2=customtkinter.CTkLabel(self, text="File Saved as 'Allocation.xlsx' at", font=customtkinter.CTkFont(size=15))
#                 self.instruct2.grid(row=2, column=1, sticky='nsew', pady=10)
                
#                 self.file1_entry = customtkinter.CTkEntry(self)
#                 self.file1_entry.grid(row=3, column=1, sticky='nsew', pady=5)
#                 self.file1_entry.insert(0, op_path)
                
#                 self.end_button=customtkinter.CTkButton(self, text="OPEN", command=self.openfile)
#                 self.end_button.grid(row=4, column=0, sticky='e', pady=20)

#                 self.end_button=customtkinter.CTkButton(self, text="EXIT", command=self.destroy)
#                 self.end_button.grid(row=4, column=2, sticky='w', pady=20)
        
#         def openfile(self):
#                 import os
#                 os.startfile(self._op_path)
        
# class Front(customtkinter.CTk):
#         #main window
#         def __init__(self):
#                 super().__init__()
                
#                 self.title(title)
#                 self.geometry(f'{800}x{300}')
#                 self.resizable(0,0)

#                 self.grid_columnconfigure((0,2), weight=0)
#                 self.grid_columnconfigure((1), weight=1)
#                 self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=0)
                
#                 self.sidebar_frame = customtkinter.CTkFrame(self, corner_radius=10)
#                 self.sidebar_frame.grid(row=6, column=0, sticky='w')
#                 self.sidebar_frame.grid_rowconfigure((0, 1), weight=1)

#                 self.instruct=customtkinter.CTkLabel(self, text="ELECTIVE ALLOCATION SYSTEM", font=customtkinter.CTkFont(size=15, weight="bold"))
#                 self.instruct.grid(row=0, column=1, sticky='nsew', pady=20)
                
#                 self.file1_label = customtkinter.CTkLabel(self, text="Select Student Choice :")
#                 self.file2_label = customtkinter.CTkLabel(self, text="Select Subject with Branch :")
#                 self.address_label = customtkinter.CTkLabel(self, text="Select Address to Store output :")

#                 self.file1_entry = customtkinter.CTkEntry(self)
#                 self.file2_entry = customtkinter.CTkEntry(self)
#                 self.address_entry = customtkinter.CTkEntry(self)

#                 self.file1_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file1)
#                 self.file2_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file2)
#                 self.folder_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_folder)

#                 self.submit_button = customtkinter.CTkButton(self, text="Submit", command=self.submit)
#                 self.instruction_button = customtkinter.CTkButton(self, text="Help", command=self.instruction)
#                 self.cread_button = customtkinter.CTkButton(self, text="Creadit", command=self.cread)

#                 self.file1_label.grid(row=1, column=0, padx=2, pady=2, sticky="w")
#                 self.file1_entry.grid(row=1, column=1, padx=2, pady=2, sticky="we")
#                 self.file1_browse_button.grid(row=1, column=2, padx=2, pady=2, sticky="e")
#                 self.file2_label.grid(row=2, column=0, padx=2, pady=2, sticky="w")
#                 self.file2_entry.grid(row=2, column=1, padx=2, pady=2, sticky="we")
#                 self.file2_browse_button.grid(row=2, column=2, padx=2, pady=2, sticky="e")
#                 self.address_label.grid(row=3, column=0, padx=2, pady=2, sticky="w")
#                 self.address_entry.grid(row=3, column=1, padx=2, pady=2, sticky="we")
#                 self.folder_browse_button.grid(row=3, column=2, padx=2, pady=2, sticky="e")
#                 self.submit_button.grid(row=5, column=1, padx=2, pady=2, sticky="n")
#                 self.instruction_button.grid(row=6, column=1, pady=5, sticky="e")
#                 self.cread_button.grid(row=6, column=2, pady=5, sticky="e")
                
#                 self.appearance_mode_label = customtkinter.CTkLabel(self.sidebar_frame, text="Appearance Mode")
#                 self.appearance_mode_label.grid(row=0, padx=5)
#                 self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(self.sidebar_frame, values=["System","Light", "Dark"],command=self.change_appearance_mode_event)
#                 self.appearance_mode_optionemenu.grid(row=1, padx=5, sticky="n")
                
#         def browse_file1(self):
#                 file_path = filedialog.askopenfilename()
#                 self.file1_entry.delete(0, tkinter.END)
#                 self.file1_entry.insert(0, file_path)

#         def browse_file2(self):
#                 file_path = filedialog.askopenfilename()
#                 self.file2_entry.delete(0, tkinter.END)
#                 self.file2_entry.insert(0, file_path)

#         def browse_folder(self):
#                 folder_path = filedialog.askdirectory()
#                 self.address_entry.delete(0, tkinter.END)
#                 self.address_entry.insert(0, folder_path)
                
#         def change_appearance_mode_event(self, new_appearance_mode: str):
#                 customtkinter.set_appearance_mode(new_appearance_mode)
                
#         def cread(self):
#                 #creadit window
#                 self = customtkinter.CTk()
#                 self.title(title)
#                 self.geometry(f'{700}x{400}')
#                 self.resizable(0,0)
        
#                 self.grid_columnconfigure((1), weight=1)
#                 self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8 ,9), weight=0)
        
#                 self.instruct=customtkinter.CTkLabel(self, text="CREDITS", font=customtkinter.CTkFont(size=20, weight="bold"))
#                 self.instruct.grid(row=0, column=1, sticky='nsew', pady=20)
                
                
#                 self.instruct1=customtkinter.CTkLabel(self, text=prt0, font=customtkinter.CTkFont(size=14, weight="bold"))
#                 self.instruct1.grid(row=1, column=1, sticky='we', pady=10)
                
#                 self.instruct1=customtkinter.CTkLabel(self, text=prt1, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct1.grid(row=2, column=1, sticky='we')

#                 self.instruct2=customtkinter.CTkLabel(self, text=prt2, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct2.grid(row=3, column=1, sticky='we')

#                 self.instruct3=customtkinter.CTkLabel(self, text=prt3, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct3.grid(row=4, column=1, sticky='we')

#                 self.instruct4=customtkinter.CTkLabel(self, text=prt4, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct4.grid(row=5, column=1, sticky='we')
        
#                 self.tmp=customtkinter.CTkLabel(self,text='')
#                 self.tmp.grid(row=6, column=1, sticky='we', pady=5)
        
#                 self.instruct5=customtkinter.CTkLabel(self, text=prt5, font=customtkinter.CTkFont(size=14, weight="bold"))
#                 self.instruct5.grid(row=7, column=1, sticky='we')
        
#                 self.instruct6=customtkinter.CTkLabel(self, text=prt6, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct6.grid(row=8, column=1, sticky='we')

#                 self.end_button=customtkinter.CTkButton(self, text="OK", command=self.destroy)
#                 self.end_button.grid(row=9, column=1, sticky='s', pady=40)
#                 self.mainloop()

#         def instruction(self):
#                 #instruction window
#                 self = customtkinter.CTk()
#                 self.title(title)
#                 self.geometry(f'{700}x{400}')
#                 self.resizable(0,0)
                
#                 self.grid_columnconfigure((0, 1), weight=1)
#                 self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=0)

#                 self.tmp=customtkinter.CTkLabel(self,text='')
#                 self.tmp.grid(row=0, column=1, sticky='nsew', pady=10)
        
#                 self.instruct=customtkinter.CTkLabel(self, text="Help Instructions", font=customtkinter.CTkFont(size=20, weight="bold"))
#                 self.instruct.grid(row=1, column=1, sticky='ew', pady=30)

#                 prt1="1. To create student choice data use google form to get information from students."
#                 prt2="2. To create subject with branch file use refence of give sample file."
#                 prt3="3. Set the column names as same as given sample file as it is Case sensitive."
#                 prt4="4. Choose proper file while browsing."
#                 prt5="5. You can be set number of choices, subjects, branches."

#                 self.instruct1=customtkinter.CTkLabel(self, text=prt1, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct1.grid(row=2, column=1, sticky='w')

#                 self.instruct2=customtkinter.CTkLabel(self, text=prt2, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct2.grid(row=3, column=1, sticky='w')

#                 self.instruct3=customtkinter.CTkLabel(self, text=prt3, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct3.grid(row=4, column=1, sticky='w')

#                 self.instruct4=customtkinter.CTkLabel(self, text=prt4, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct4.grid(row=5, column=1, sticky='w')
                
#                 self.instruct4=customtkinter.CTkLabel(self, text=prt5, font=customtkinter.CTkFont(size=12, weight="bold"))
#                 self.instruct4.grid(row=6, column=1, sticky='w')

#                 self.end_button=customtkinter.CTkButton(self, text="OK", command=self.destroy)
#                 self.end_button.grid(row=7, column=1, sticky='s', pady=50)
#                 self.mainloop()
                
#         def submit(self):
#                 lst_path = self.file1_entry.get()
#                 sub_path= self.file2_entry.get()
#                 op_path = self.address_entry.get()
                
#                 self.destroy()
#                 allocate=allocation()
#                 allocate.allocationprocess(lst_path, sub_path, op_path)

# class allocation():
#     def allocationprocess(self, lst_path, sub_path, op_path):
#         #getting Files
#         df1 = pd.read_excel(lst_path)
#         df2 = pd.read_excel(sub_path)

#         #sorting
#         student_data= df1.sort_values(by='Timestamp', ascending=True)
#         #temp_df1 = temp_df1.sort_values(by='First Name', ascending=True)
#         #temp_df1 = temp_df1.sort_values(by='Last Name', ascending=True)
#         #student_data = temp_df1.sort_values(by='CGPA', ascending=False)
       

#         #List Declarations
#         sub,branch,f_name,m_name,l_name,roll,div,subject,st_branch,st_cgpa,prn,seats=[[] for i in range (12)]
        
#         #Getting Subject and Branches
#         for _, ele in df2.iterrows():
#                 sub.append(ele['Subject'])
#                 branch.append(ele['Branch'])
#                 seats.append(ele['Seats'])

#         #Declaring Seats per subject as User given
#         subjects_capacity = {sub[i]: seats[i] for i in range(len(sub))}
#         subjects_branch ={sub[i] : branch[i] for i in range (len(sub))}

#         #Alloting
#         for _, student in student_data.iterrows():
#                 for i in range(len(sub)): 
#                         subject_choice = student[f'[Choice {i+1}]']
#                         branch=student['Branch']
#                         if subjects_capacity[subject_choice] > 0 and subjects_branch[subject_choice] != branch and student['PRN'] not in prn:
#                                 f_name.append(student['First Name'])
#                                 m_name.append(student['Middle Name'])
#                                 l_name.append(student['Last Name'])
#                                 div.append(student['Div'])
#                                 st_cgpa.append(student['CGPA'])
#                                 roll.append(student['Roll No.'])
#                                 subject.append(subject_choice)
#                                 st_branch.append(branch)
#                                 prn.append(student['PRN'])
#                                 subjects_capacity[subject_choice] -= 1
#                                 break
        
#         Full_name=[f'{f_name[i]} {m_name[i]} {l_name[i]}' for i in range (len(f_name))]
#         #Storing to Output File
#         op_path=f'{op_path}/Alloted.xlsx'
#         wr=[0]*len(sub)
#         write = pd.ExcelWriter(path=op_path,engine='xlsxwriter')
#         for ele in range(len(sub)):
#                 temp_name,temp_roll,temp_sub,temp_branch,temp_div,temp_cgpa,temp_prn=[[] for i in range (7)]
#                 for ele1 in range(len(f_name)):
#                         if sub[ele]==subject[ele1]:
#                                 temp_name.append(Full_name[ele1])
#                                 temp_roll.append(roll[ele1])
#                                 temp_div.append(div[ele1])
#                                 temp_sub.append(subject[ele1])
#                                 temp_branch.append(st_branch[ele1])
#                                 temp_cgpa.append(st_cgpa[ele1])
#                                 temp_prn.append(prn[ele1])
                    
#                 wr[ele]=(pd.DataFrame({'PRN': temp_prn, 'Division':temp_div, 'Roll No.':temp_roll, 'Branch': temp_branch, 'Name': temp_name, 'CGPA' : temp_cgpa, 'Subject' : temp_sub}))
#                 wr[ele].to_excel(write,sheet_name=subjects_branch[sub[ele]],index=False)
#         write.close()
    
#         end = EXIT(op_path)        
#         end.mainloop()

# front = Front()        
# front.mainloop()


import pandas as pd
import tkinter.messagebox
import customtkinter
from tkinter import filedialog

# Setting default appearance as 'SYSTEM' and buttons color to 'BLUE'
customtkinter.set_appearance_mode("System")
customtkinter.set_default_color_theme("blue")

global title
title = "Open Elective Subject Allotment System.exe"

class EXIT(customtkinter.CTk):
    # Exiting window
    def __init__(self, op_path):
        self._op_path = op_path
        super().__init__()

        self.title(title)
        self.geometry(f'{800}x{300}')
        self.resizable(0, 0)

        self.grid_columnconfigure((0, 2), weight=0)
        self.grid_columnconfigure((1), weight=1)
        self.grid_rowconfigure((0, 1, 2, 3, 4), weight=0)

        self.instruct1 = customtkinter.CTkLabel(self, text="Process Done", font=customtkinter.CTkFont(size=20, weight="bold"))
        self.instruct1.grid(row=1, column=1, sticky='nsew', pady=25)

        self.instruct2 = customtkinter.CTkLabel(self, text="File Saved as 'Allocation.xlsx' at", font=customtkinter.CTkFont(size=15))
        self.instruct2.grid(row=2, column=1, sticky='nsew', pady=10)

        self.file1_entry = customtkinter.CTkEntry(self)
        self.file1_entry.grid(row=3, column=1, sticky='nsew', pady=5)
        self.file1_entry.insert(0, op_path)

        self.end_button = customtkinter.CTkButton(self, text="OPEN", command=self.openfile)
        self.end_button.grid(row=4, column=0, sticky='e', pady=20)

        self.end_button = customtkinter.CTkButton(self, text="EXIT", command=self.destroy)
        self.end_button.grid(row=4, column=2, sticky='w', pady=20)

    def openfile(self):
        import os
        os.startfile(self._op_path)

class Front(customtkinter.CTk):
    # Main window
    def __init__(self):
        super().__init__()

        self.title(title)
        self.geometry(f'{800}x{300}')
        self.resizable(0, 0)

        self.grid_columnconfigure((0, 2), weight=0)
        self.grid_columnconfigure((1), weight=1)
        self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=0)

        self.sidebar_frame = customtkinter.CTkFrame(self, corner_radius=10)
        self.sidebar_frame.grid(row=6, column=0, sticky='w')
        self.sidebar_frame.grid_rowconfigure((0, 1), weight=1)

        self.instruct = customtkinter.CTkLabel(self, text="ELECTIVE ALLOCATION SYSTEM", font=customtkinter.CTkFont(size=15, weight="bold"))
        self.instruct.grid(row=0, column=1, sticky='nsew', pady=20)

        # Labels and entries for file inputs and output directory
        self.file1_label = customtkinter.CTkLabel(self, text="Select Student Choice :")
        self.file2_label = customtkinter.CTkLabel(self, text="Select Subject with Branch :")
        self.address_label = customtkinter.CTkLabel(self, text="Select Address to Store output :")

        self.file1_entry = customtkinter.CTkEntry(self)
        self.file2_entry = customtkinter.CTkEntry(self)
        self.address_entry = customtkinter.CTkEntry(self)

        self.file1_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file1)
        self.file2_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file2)
        self.folder_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_folder)

        self.submit_button = customtkinter.CTkButton(self, text="Submit", command=self.submit)
        self.instruction_button = customtkinter.CTkButton(self, text="Help", command=self.instruction)
        self.cread_button = customtkinter.CTkButton(self, text="Credit", command=self.cread)

        # Layout management
        self.file1_label.grid(row=1, column=0, padx=2, pady=2, sticky="w")
        self.file1_entry.grid(row=1, column=1, padx=2, pady=2, sticky="we")
        self.file1_browse_button.grid(row=1, column=2, padx=2, pady=2, sticky="e")
        self.file2_label.grid(row=2, column=0, padx=2, pady=2, sticky="w")
        self.file2_entry.grid(row=2, column=1, padx=2, pady=2, sticky="we")
        self.file2_browse_button.grid(row=2, column=2, padx=2, pady=2, sticky="e")
        self.address_label.grid(row=3, column=0, padx=2, pady=2, sticky="w")
        self.address_entry.grid(row=3, column=1, padx=2, pady=2, sticky="we")
        self.folder_browse_button.grid(row=3, column=2, padx=2, pady=2, sticky="e")
        self.submit_button.grid(row=5, column=1, padx=2, pady=2, sticky="n")
        self.instruction_button.grid(row=6, column=1, pady=5, sticky="e")
        self.cread_button.grid(row=6, column=2, pady=5, sticky="e")

        # Appearance mode options
        self.appearance_mode_label = customtkinter.CTkLabel(self.sidebar_frame, text="Appearance Mode")
        self.appearance_mode_label.grid(row=0, padx=5)
        self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(self.sidebar_frame, values=["System", "Light", "Dark"], command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=1, padx=5, sticky="n")

    def browse_file1(self):
        # Browse and select the student choice file
        file_path = filedialog.askopenfilename()
        self.file1_entry.delete(0, tkinter.END)
        self.file1_entry.insert(0, file_path)

    def browse_file2(self):
        # Browse and select the subject with branch file
        file_path = filedialog.askopenfilename()
        self.file2_entry.delete(0, tkinter.END)
        self.file2_entry.insert(0, file_path)

    def browse_folder(self):
        # Browse and select the output directory
        folder_path = filedialog.askdirectory()
        self.address_entry.delete(0, tkinter.END)
        self.address_entry.insert(0, folder_path)

    def change_appearance_mode_event(self, new_appearance_mode: str):
        # Change appearance mode based on user selection
        customtkinter.set_appearance_mode(new_appearance_mode)

    def cread(self):
        # Display credits window
        credits_window = customtkinter.CTk()
        credits_window.title(title)
        credits_window.geometry(f'{700}x{400}')
        credits_window.resizable(0, 0)

        credits_window.grid_columnconfigure((1), weight=1)
        credits_window.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9), weight=0)

        instruct = customtkinter.CTkLabel(credits_window, text="CREDITS", font=customtkinter.CTkFont(size=20, weight="bold"))
        instruct.grid(row=0, column=1, sticky='nsew', pady=20)

        # Display credits information
        instruct1 = customtkinter.CTkLabel(credits_window, text=prt0, font=customtkinter.CTkFont(size=14, weight="bold"))
        instruct1.grid(row=1, column=1, sticky='we', pady=10)

        instruct1 = customtkinter.CTkLabel(credits_window, text=prt1, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct1.grid(row=2, column=1, sticky='we')

        instruct2 = customtkinter.CTkLabel(credits_window, text=prt2, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct2.grid(row=3, column=1, sticky='we')

        instruct3 = customtkinter.CTkLabel(credits_window, text=prt3, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct3.grid(row=4, column=1, sticky='we')

        instruct4 = customtkinter.CTkLabel(credits_window, text=prt4, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct4.grid(row=5, column=1, sticky='we')

        instruct5 = customtkinter.CTkLabel(credits_window, text=prt5, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct5.grid(row=6, column=1, sticky='we')

        instruct6 = customtkinter.CTkLabel(credits_window, text=prt6, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct6.grid(row=7, column=1, sticky='we')

        instruct7 = customtkinter.CTkLabel(credits_window, text=prt7, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct7.grid(row=8, column=1, sticky='we')

        instruct8 = customtkinter.CTkLabel(credits_window, text=prt8, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct8.grid(row=9, column=1, sticky='we')

        exit_button = customtkinter.CTkButton(credits_window, text="EXIT", command=credits_window.destroy)
        exit_button.grid(row=10, column=1, pady=20)

        credits_window.mainloop()

    def instruction(self):
        # Display help/instruction window
        instruction_window = customtkinter.CTk()
        instruction_window.title(title)
        instruction_window.geometry(f'{800}x{500}')
        instruction_window.resizable(0, 0)

        instruction_window.grid_columnconfigure((1), weight=1)
        instruction_window.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=0)

        instruct = customtkinter.CTkLabel(instruction_window, text="INSTRUCTIONS", font=customtkinter.CTkFont(size=20, weight="bold"))
        instruct.grid(row=0, column=1, sticky='nsew', pady=20)

        # Display help information
        instruct1 = customtkinter.CTkLabel(instruction_window, text=help1, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct1.grid(row=1, column=1, sticky='we', pady=10)

        instruct2 = customtkinter.CTkLabel(instruction_window, text=help2, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct2.grid(row=2, column=1, sticky='we')

        instruct3 = customtkinter.CTkLabel(instruction_window, text=help3, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct3.grid(row=3, column=1, sticky='we')

        instruct4 = customtkinter.CTkLabel(instruction_window, text=help4, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct4.grid(row=4, column=1, sticky='we')

        instruct5 = customtkinter.CTkLabel(instruction_window, text=help5, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct5.grid(row=5, column=1, sticky='we')

        instruct6 = customtkinter.CTkLabel(instruction_window, text=help6, font=customtkinter.CTkFont(size=12, weight="bold"))
        instruct6.grid(row=6, column=1, sticky='we')

        exit_button = customtkinter.CTkButton(instruction_window, text="EXIT", command=instruction_window.destroy)
        exit_button.grid(row=7, column=1, pady=20)

        instruction_window.mainloop()

    def submit(self):
        # Handle form submission and data processing
        import os
        import re

        file1 = self.file1_entry.get()
        file2 = self.file2_entry.get()
        address = self.address_entry.get()

        if not file1 or not file2 or not address:
            tkinter.messagebox.showerror(title, "Please fill all the required fields.")
            return

        try:
            data1 = pd.read_excel(file1)
            data2 = pd.read_excel(file2)
        except Exception as e:
            tkinter.messagebox.showerror(title, f"Error loading files: {e}")
            return

        try:
            if not os.path.exists(address):
                os.makedirs(address)

            op_path = os.path.join(address, "Allotted.xlsx")

            df = pd.DataFrame({'Student ID': [], 'Subject Allotted': []})

            data1.set_index("Roll Number", inplace=True)
            data2.set_index("Subject", inplace=True)

            rows = []
            for i in range(data1.shape[0]):
                student_id = data1.index[i]
                for j in range(1, len(data1.columns)):
                    subject_choice = data1.iloc[i, j]
                    if not pd.isna(subject_choice):
                        if subject_choice in data2.index:
                            subject_cap = data2.loc[subject_choice, "Capacity"]
                            if subject_cap > 0:
                                data2.loc[subject_choice, "Capacity"] -= 1
                                rows.append({"Student ID": student_id, "Subject Allotted": subject_choice})
                                break

            df = pd.concat([df, pd.DataFrame(rows)], ignore_index=True)

            df.to_excel(op_path, index=False)
            tkinter.messagebox.showinfo(title, f"Allotment successful. File saved at {op_path}")
            EXIT(op_path).mainloop()

        except Exception as e:
            tkinter.messagebox.showerror(title, f"Error processing data: {e}")

if __name__ == "__main__":
    app = Front()
    app.mainloop()


# /////////////////////////////////////////////////////////////////////////////////////////////

# import pandas as pd
# import tkinter.messagebox
# import customtkinter
# from tkinter import filedialog

# # Setting default appearance as 'SYSTEM' and buttons color to 'BLUE'
# customtkinter.set_appearance_mode("System")
# customtkinter.set_default_color_theme("blue")

# global title
# title = "Open Elective Subject Allotment System.exe"

# class EXIT(customtkinter.CTk):
#     # Exiting window
#     def _init_(self, op_path):
#         self._op_path = op_path
#         super()._init_()

#         self.title(title)
#         self.geometry(f'{800}x{300}')
#         self.resizable(0, 0)

#         self.grid_columnconfigure((0, 2), weight=0)
#         self.grid_columnconfigure((1), weight=1)
#         self.grid_rowconfigure((0, 1, 2, 3, 4), weight=0)

#         self.instruct1 = customtkinter.CTkLabel(self, text="Process Done", font=customtkinter.CTkFont(size=20, weight="bold"))
#         self.instruct1.grid(row=1, column=1, sticky='nsew', pady=25)

#         self.instruct2 = customtkinter.CTkLabel(self, text="File Saved as 'Allocation.xlsx' at", font=customtkinter.CTkFont(size=15))
#         self.instruct2.grid(row=2, column=1, sticky='nsew', pady=10)

#         self.file1_entry = customtkinter.CTkEntry(self)
#         self.file1_entry.grid(row=3, column=1, sticky='nsew', pady=5)
#         self.file1_entry.insert(0, op_path)

#         self.end_button = customtkinter.CTkButton(self, text="OPEN", command=self.openfile)
#         self.end_button.grid(row=4, column=0, sticky='e', pady=20)

#         self.end_button = customtkinter.CTkButton(self, text="EXIT", command=self.destroy)
#         self.end_button.grid(row=4, column=2, sticky='w', pady=20)

#     def openfile(self):
#         import os
#         os.startfile(self._op_path)

# class Front(customtkinter.CTk):
#     # Main window
#     def _init_(self):
#         super()._init_()

#         self.title(title)
#         self.geometry(f'{800}x{300}')
#         self.resizable(0, 0)

#         self.grid_columnconfigure((0, 2), weight=0)
#         self.grid_columnconfigure((1), weight=1)
#         self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=0)

#         self.sidebar_frame = customtkinter.CTkFrame(self, corner_radius=10)
#         self.sidebar_frame.grid(row=6, column=0, sticky='w')
#         self.sidebar_frame.grid_rowconfigure((0, 1), weight=1)

#         self.instruct = customtkinter.CTkLabel(self, text="ELECTIVE ALLOCATION SYSTEM", font=customtkinter.CTkFont(size=15, weight="bold"))
#         self.instruct.grid(row=0, column=1, sticky='nsew', pady=20)

#         # Labels and entries for file inputs and output directory
#         self.file1_label = customtkinter.CTkLabel(self, text="Select Student Choice :")
#         self.file2_label = customtkinter.CTkLabel(self, text="Select Subject with Branch :")
#         self.address_label = customtkinter.CTkLabel(self, text="Select Address to Store output :")

#         self.file1_entry = customtkinter.CTkEntry(self)
#         self.file2_entry = customtkinter.CTkEntry(self)
#         self.address_entry = customtkinter.CTkEntry(self)

#         self.file1_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file1)
#         self.file2_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_file2)
#         self.folder_browse_button = customtkinter.CTkButton(self, text="Browse", command=self.browse_folder)

#         self.submit_button = customtkinter.CTkButton(self, text="Submit", command=self.submit)
#         self.instruction_button = customtkinter.CTkButton(self, text="Help", command=self.instruction)
#         self.cread_button = customtkinter.CTkButton(self, text="Creadit", command=self.cread)

#         # Layout management
#         self.file1_label.grid(row=1, column=0, padx=2, pady=2, sticky="w")
#         self.file1_entry.grid(row=1, column=1, padx=2, pady=2, sticky="we")
#         self.file1_browse_button.grid(row=1, column=2, padx=2, pady=2, sticky="e")
#         self.file2_label.grid(row=2, column=0, padx=2, pady=2, sticky="w")
#         self.file2_entry.grid(row=2, column=1, padx=2, pady=2, sticky="we")
#         self.file2_browse_button.grid(row=2, column=2, padx=2, pady=2, sticky="e")
#         self.address_label.grid(row=3, column=0, padx=2, pady=2, sticky="w")
#         self.address_entry.grid(row=3, column=1, padx=2, pady=2, sticky="we")
#         self.folder_browse_button.grid(row=3, column=2, padx=2, pady=2, sticky="e")
#         self.submit_button.grid(row=5, column=1, padx=2, pady=2, sticky="n")
#         self.instruction_button.grid(row=6, column=1, pady=5, sticky="e")
#         self.cread_button.grid(row=6, column=2, pady=5, sticky="e")

#         # Appearance mode options
#         self.appearance_mode_label = customtkinter.CTkLabel(self.sidebar_frame, text="Appearance Mode")
#         self.appearance_mode_label.grid(row=0, padx=5)
#         self.appearance_mode_optionemenu = customtkinter.CTkOptionMenu(self.sidebar_frame, values=["System", "Light", "Dark"], command=self.change_appearance_mode_event)
#         self.appearance_mode_optionemenu.grid(row=1, padx=5, sticky="n")

#     def browse_file1(self):
#         # Browse and select the student choice file
#         file_path = filedialog.askopenfilename()
#         self.file1_entry.delete(0, tkinter.END)
#         self.file1_entry.insert(0, file_path)

#     def browse_file2(self):
#         # Browse and select the subject with branch file
#         file_path = filedialog.askopenfilename()
#         self.file2_entry.delete(0, tkinter.END)
#         self.file2_entry.insert(0, file_path)

#     def browse_folder(self):
#         # Browse and select the output directory
#         folder_path = filedialog.askdirectory()
#         self.address_entry.delete(0, tkinter.END)
#         self.address_entry.insert(0, folder_path)

#     def change_appearance_mode_event(self, new_appearance_mode: str):
#         # Change appearance mode based on user selection
#         customtkinter.set_appearance_mode(new_appearance_mode)

#     def cread(self):
#         # Display credits window
#         self = customtkinter.CTk()
#         self.title(title)
#         self.geometry(f'{700}x{400}')
#         self.resizable(0, 0)

#         self.grid_columnconfigure((1), weight=1)
#         self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9), weight=0)

#         self.instruct = customtkinter.CTkLabel(self, text="CREDITS", font=customtkinter.CTkFont(size=20, weight="bold"))
#         self.instruct.grid(row=0, column=1, sticky='nsew', pady=20)

#         # Display credits information
#         self.instruct1 = customtkinter.CTkLabel(self, text=prt0, font=customtkinter.CTkFont(size=14, weight="bold"))
#         self.instruct1.grid(row=1, column=1, sticky='we', pady=10)

#         self.instruct1 = customtkinter.CTkLabel(self, text=prt1, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct1.grid(row=2, column=1, sticky='we')

#         self.instruct2 = customtkinter.CTkLabel(self, text=prt2, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct2.grid(row=3, column=1, sticky='we')

#         self.instruct3 = customtkinter.CTkLabel(self, text=prt3, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct3.grid(row=4, column=1, sticky='we')

#         self.instruct4 = customtkinter.CTkLabel(self, text=prt4, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct4.grid(row=5, column=1, sticky='we')

#         self.tmp = customtkinter.CTkLabel(self, text='')
#         self.tmp.grid(row=6, column=1, sticky='we')

#         self.instruct5 = customtkinter.CTkLabel(self, text=prt5, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct5.grid(row=7, column=1, sticky='we')

#         self.tmp = customtkinter.CTkLabel(self, text='')
#         self.tmp.grid(row=8, column=1, sticky='we')

#         self.end_button = customtkinter.CTkButton(self, text="EXIT", command=self.destroy)
#         self.end_button.grid(row=9, column=1, sticky='nsew', pady=10)

#     def instruction(self):
#         # Display instructions window
#         self = customtkinter.CTk()
#         self.title(title)
#         self.geometry(f'{700}x{400}')
#         self.resizable(0, 0)

#         self.grid_columnconfigure((0), weight=1)
#         self.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=0)

#         self.instruct = customtkinter.CTkLabel(self, text="HELP", font=customtkinter.CTkFont(size=20, weight="bold"))
#         self.instruct.grid(row=0, column=0, sticky='nsew', pady=20)

#         # Display help information
#         self.instruct1 = customtkinter.CTkLabel(self, text=help0, font=customtkinter.CTkFont(size=14, weight="bold"))
#         self.instruct1.grid(row=1, column=0, sticky='we')

#         self.instruct1 = customtkinter.CTkLabel(self, text=help1, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct1.grid(row=2, column=0, sticky='we')

#         self.instruct2 = customtkinter.CTkLabel(self, text=help2, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct2.grid(row=3, column=0, sticky='we')

#         self.instruct3 = customtkinter.CTkLabel(self, text=help3, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct3.grid(row=4, column=0, sticky='we')

#         self.instruct4 = customtkinter.CTkLabel(self, text=help4, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct4.grid(row=5, column=0, sticky='we')

#         self.instruct5 = customtkinter.CTkLabel(self, text=help5, font=customtkinter.CTkFont(size=12, weight="bold"))
#         self.instruct5.grid(row=6, column=0, sticky='we')

#         self.tmp = customtkinter.CTkLabel(self, text='')
#         self.tmp.grid(row=7, column=0, sticky='we')

#         self.end_button = customtkinter.CTkButton(self, text="EXIT", command=self.destroy)
#         self.end_button.grid(row=8, column=0, sticky='nsew', pady=10)

#     def submit(self):
#         # Retrieve file paths and output directory from entries
#         file1 = self.file1_entry.get()
#         file2 = self.file2_entry.get()
#         address = self.address_entry.get()

#         # Check if all required fields are filled
#         if file1 == '' or file2 == '' or address == '':
#             tkinter.messagebox.showerror("Error", "Please fill in all the entries")
#         else:
#             self.destroy()
#             process = allocation()
#             process.allocationprocess(file1, file2, address)

# class allocation():
#     def allocationprocess(self, lst_path, sub_path, op_path):
#         # Load data from input Excel files
#         df1 = pd.read_excel(lst_path)  # Student choices
#         df2 = pd.read_excel(sub_path)  # Subject details

#         # Sort student data by 'Timestamp' to prioritize earlier submissions
#         student_data = df1.sort_values(by='Timestamp', ascending=True)

#         # Initialize lists to store data
#         sub, branch, name, roll, subject, st_branch, seats = [[] for _ in range(7)]

#         # Extract subject and branch information from the second file
#         for _, ele in df2.iterrows():
#             sub.append(ele['Subject'])          # List of subjects
#             branch.append(ele['Department'])    # List of branches corresponding to subjects
#             seats.append(ele['Seats'])          # Number of available seats for each subject

#         # Create dictionaries for quick lookup of subject capacities and branches
#         subjects_capacity = {sub[i]: seats[i] for i in range(len(sub))}
#         subjects_branch = {sub[i]: branch[i] for i in range(len(branch))}

#         # Track processed roll numbers to avoid duplication
#         processed_roll_numbers = set()

#         # Iterate over each student to allocate subjects
#         for _, student in student_data.iterrows():
#             roll_number = student['Roll No']

#             # Skip processing if this roll number has already been processed
#             if roll_number in processed_roll_numbers:
#                 continue

#             # Check each choice of the student to allocate a subject
#             for i in range(len(sub)):
#                 choice_col = f'Choice {i+1}'  # Column name for the i-th choice

#                 if choice_col in student_data.columns:
#                     subject_choice = student[choice_col]

#                     # Check if the subject choice is valid and available
#                     if pd.notna(subject_choice):  # Ensure the choice is not NaN or None
#                         branch = student['Department']
#                         if (subject_choice in subjects_capacity and
#                                 subjects_capacity[subject_choice] > 0 and
#                                 subjects_branch.get(subject_choice) != branch):
#                             # Allocate the subject to the student
#                             name.append(student['Name'])
#                             roll.append(roll_number)
#                             subject.append(subject_choice)
#                             st_branch.append(branch)

#                             # Decrease the number of available seats for the allocated subject
#                             subjects_capacity[subject_choice] -= 1

#                             # Mark the roll number as processed
#                             processed_roll_numbers.add(roll_number)
#                             break
#                 else:
#                     print(f"Column {choice_col} is missing in the input file.")

#         # Write the allocation results to an output Excel file
#         op_path = f'{op_path}/Allot7.xlsx'
#         wr = [0] * len(sub)
#         write = pd.ExcelWriter(path=op_path, engine='xlsxwriter')

#         for ele in range(len(sub)):
#             temp_name, temp_roll, temp_sub, temp_branch = [[] for _ in range(4)]

#             # Collect data for each subject
#             for ele1 in range(len(name)):
#                 if sub[ele] == subject[ele1]:
#                     temp_name.append(name[ele1])
#                     temp_roll.append(roll[ele1])
#                     temp_sub.append(subject[ele1])
#                     temp_branch.append(st_branch[ele1])

#             # Write the data to an Excel sheet for each subject
#             wr[ele] = pd.DataFrame({
#                 # 'S.No': range(1, len(temp_name) + 1),
#                 'Roll Number': temp_roll,
#                 'Name': temp_name,
#                 'Branch': temp_branch,
#                 'Alloted Subject': temp_sub
#             })
#             wr[ele].to_excel(write, sheet_name=subjects_branch[sub[ele]], index=False)

#         # Close the Excel writer
#         write.close()

#         # Open the results window
#         end = EXIT(op_path)
#         end.mainloop()

# if __name__ == "__main__":
#     app = Front()
#     app.mainloop()