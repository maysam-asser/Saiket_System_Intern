import customtkinter as ctk
import requests

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

app = ctk.CTk()
app.title("Currency Converter")
app.geometry("400x300")

currencies = ["USD", "EUR", "GBP", "JPY", "CAD", "AUD", "CHF", "CNY"]

def convert():
 try:
  amount = float(entry_amount.get())
  from_cur = combo_from.get()
  to_cur = combo_to.get()

  if from_cur == to_cur:
   label_result.configure(text=f"{amount:.2f} {from_cur} = {amount:.2f} {to_cur}")
   return

  url=f"https://api.frankfurter.app/latest?amount={amount}&from={from_cur}&to={to_cur}"
  response=requests.get(url)
  data=response.json()

  if "rates" in data and to_cur in data["rates"]:
   result= data["rates"][to_cur]
   label_result.configure(text=f"{amount} {from_cur} = {round(result,2)} {to_cur}")
  else:
   label_result.configure(text="conversion failed")

 except ValueError:
  label_result.configure(text="enter a valid number ")
 except Exception:
  label_result.configure(text="error happened")

label_title=ctk.CTkLabel(app, text="Currency Converter", font=ctk.CTkFont(size=20, weight="bold"))
label_title.pack(pady=10)

entry_amount=ctk.CTkEntry(app, placeholder_text="Enter amount")
entry_amount.pack(pady=5)

combo_from=ctk.CTkComboBox(app, values=currencies)
combo_from.set("USD")
combo_from.pack(pady=5)

combo_to=ctk.CTkComboBox(app, values=currencies)
combo_to.set("EUR")
combo_to.pack(pady=5)

btn_convert= ctk.CTkButton(app, text="Convert", command=convert)
btn_convert.pack(pady=10)

label_result =ctk.CTkLabel(app, text="", font=ctk.CTkFont(size=15))
label_result.pack(pady=10)

app.mainloop()  