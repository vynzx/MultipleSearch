import customtkinter as ctk
import pywinstyles  
import webbrowser
from urllib.parse import quote
    
def main():
    if entry.get():
      search = quote(entry.get().strip())
    else:
        return
    engines_urls = [
        (brave, f"https://search.brave.com/search?q={search}"),
        (google, f"https://www.google.com/search?q={search}"),
        (duckduckgo, f"https://duckduckgo.com/?q={search}"),
        (yandex, f"https://yandex.com/search/?text={search}"),
        (yahoo, f"https://search.yahoo.com/search?p={search}"),
        (ibou, f"https://www.ibou.com/recherche?q={search}"),
        (bing, f"https://www.bing.com/search?q={search}"),
        (lilo, f"https://search.lilo.org/?q={search}"),
        (qwant, f"https://www.qwant.com/?l=en&q={search}"),
        (qwantjr, f"https://www.qwantjunior.com/?q={search}"),
        (ecosia, f"https://www.ecosia.org/search?q={search}")
    ]
    for checkbox, engine_url in engines_urls:
        if checkbox.get():
            webbrowser.open_new_tab(engine_url)
# Window
app = ctk.CTk()
app.geometry("1920x1080")
app.title("MultipleSearch")
app.configure(fg_color="#000000")
pywinstyles.apply_style(app, 'optimised')
title = ctk.CTkLabel(app, text="MultipleSearch", font=("", 55, "bold"), text_color="white")
title.pack(pady=(40, 20))
entry = ctk.CTkEntry(app, placeholder_text="What do you want to search ?")
entry.pack()
brave = ctk.CTkCheckBox(app, text="Brave", text_color="white")
brave.pack()
google = ctk.CTkCheckBox(app, text="Google", text_color="white")
google.pack()
duckduckgo = ctk.CTkCheckBox(app, text="DuckDuckGo", text_color="white")
duckduckgo.pack()
yandex = ctk.CTkCheckBox(app, text="Yandex", text_color="white")
yandex.pack()
yahoo = ctk.CTkCheckBox(app, text="Yahoo", text_color="white")
yahoo.pack()
ibou = ctk.CTkCheckBox(app, text="Ibou", text_color="white")
ibou.pack()
bing = ctk.CTkCheckBox(app, text="Bing", text_color="white")
bing.pack()
lilo = ctk.CTkCheckBox(app, text="Lilo", text_color="white")
lilo.pack()
qwant = ctk.CTkCheckBox(app, text="Qwant", text_color="white")
qwant.pack()
qwantjr = ctk.CTkCheckBox(app, text="Qwant Junior", text_color="white")
qwantjr.pack()
ecosia = ctk.CTkCheckBox(app, text="Ecosia", text_color="white")
ecosia.pack()
launch = ctk.CTkButton(app, text="Search", fg_color="white", text_color="black", command=main)
launch.pack(pady=(24, 1))


app.mainloop()