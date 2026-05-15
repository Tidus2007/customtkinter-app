import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("500x600")
app.title("Painel Gamer")

# ---------------- LABEL ----------------
titulo = ctk.CTkLabel(app, text="Painel Gamer", font=("Arial", 24))
titulo.pack(pady=10)

# ---------------- BUTTON ----------------
def clicar():
    resultado.configure(text="Botão clicado!")

botao = ctk.CTkButton(app, text="Clique Aqui", command=clicar)
botao.pack(pady=10)

# ---------------- SLIDER ----------------
def atualizar(valor):
    progresso.set(valor / 100)
    valor_slider.configure(text=f"Volume: {int(valor)}")

slider = ctk.CTkSlider(app, from_=0, to=100, command=atualizar)
slider.pack(pady=10)

valor_slider = ctk.CTkLabel(app, text="Volume: 0")
valor_slider.pack()

# ---------------- RADIO BUTTON ----------------
radio_var = ctk.StringVar(value="")

radio1 = ctk.CTkRadioButton(app, text="Modo Solo", variable=radio_var, value="Solo")
radio2 = ctk.CTkRadioButton(app, text="Modo Squad", variable=radio_var, value="Squad")

radio1.pack()
radio2.pack()

# ---------------- CHECKBOX ----------------
checkbox = ctk.CTkCheckBox(app, text="Ativar Notificações")
checkbox.pack(pady=10)

# ---------------- PROGRESS BAR ----------------
progresso = ctk.CTkProgressBar(app)
progresso.pack(pady=10)
progresso.set(0)

# ---------------- COMBOBOX ----------------
combo = ctk.CTkComboBox(app, values=["FPS", "RPG", "Corrida"])
combo.pack(pady=10)

# ---------------- SWITCH ----------------
switch = ctk.CTkSwitch(app, text="Modo Noturno")
switch.pack(pady=10)

# ---------------- RESULTADO ----------------
resultado = ctk.CTkLabel(app, text="")
resultado.pack(pady=20)

app.mainloop()