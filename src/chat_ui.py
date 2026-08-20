import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from chatbot import reply
BG="#0d1218"; CARD="#151c25"; TEXT="#e7edf4"; MUTED="#7e8a99"; ACCENT="#62d99a"
class App(tk.Tk):
    def __init__(self):
        super().__init__(); self.title("Support Desk"); self.geometry("980x650"); self.configure(bg=BG); self.build()
    def build(self):
        side=tk.Frame(self,bg=CARD,width=235); side.pack(side="left",fill="y")
        tk.Label(side,text="SUPPORT DESK",bg=CARD,fg=TEXT,font=("Segoe UI",14,"bold")).pack(anchor="w",padx=22,pady=(28,32))
        for x in ["Inbox","Conversations","Knowledge base","Settings"]: tk.Label(side,text=x,bg=CARD,fg=TEXT if x=="Conversations" else MUTED,anchor="w").pack(fill="x",padx=22,pady=10)
        tk.Label(side,text="MODEL",bg=CARD,fg=MUTED,font=("Segoe UI",9,"bold")).pack(anchor="w",padx=22,pady=(35,5))
        tk.Label(side,text="●  Local classifier",bg=CARD,fg=ACCENT,anchor="w").pack(fill="x",padx=22)
        body=tk.Frame(self,bg=BG); body.pack(fill="both",expand=True,padx=24,pady=22)
        head=tk.Frame(body,bg=BG); head.pack(fill="x"); tk.Label(head,text="Customer conversation",bg=BG,fg=TEXT,font=("Segoe UI",21,"bold")).pack(side="left"); tk.Label(head,text="Intent routing",bg=BG,fg=MUTED).pack(side="left",padx=12,pady=8)
        self.chat=ScrolledText(body,bg=CARD,fg=TEXT,insertbackground="white",relief="flat",font=("Segoe UI",11),padx=18,pady=15); self.chat.pack(fill="both",expand=True,pady=18)
        row=tk.Frame(body,bg=BG); row.pack(fill="x"); self.entry=tk.Entry(row,bg=CARD,fg=TEXT,insertbackground=TEXT,relief="flat"); self.entry.pack(side="left",fill="x",expand=True,ipady=11); self.entry.bind("<Return>",lambda e:self.send()); tk.Button(row,text="Send",command=self.send,bg=ACCENT,fg="#07120b",relief="flat",padx=22).pack(side="left",padx=(9,0),ipady=9)
    def send(self):
        q=self.entry.get().strip()
        if not q:return
        self.chat.insert("end",f"You\n{q}\n\nAssistant\n{reply(q)}\n\n"); self.chat.see("end"); self.entry.delete(0,"end")
if __name__=="__main__": App().mainloop()
