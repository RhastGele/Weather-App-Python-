import requests
from tkinter import *
import messagebox


window = Tk()
window.geometry("300x300")
window.title("Weather App")



def search():

    try:
        city = input_entry.get()
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()
        sicaklik = data['current_condition'][0]['temp_C']
        durum_eng = data['current_condition'][0]['weatherDesc'][0]['value']
        durum = ceviri.get(durum_eng, durum_eng)
        result_window = Toplevel()
        result_window.geometry("300x300")
        result_window.title("Result")
        label_sıcaklık = Label(result_window, text=f"{city}de sıcaklık: {sicaklik}derece", font=("Arial", 13))
        label_sıcaklık.pack(pady=20)
        label_durum = Label(result_window, text=f"{city}de hava durumu: {durum}",font=("Arial", 13))
        label_durum.pack(pady=10)
    except:
        messagebox.showerror(title="Error", message="Türkçe Karakter bulundurma ve büyük harfle yaz ya da yazdığın şehrin var olduğundan emin ol")







header_label = Label(window, text="Weather App", font=("Arial", 20), pady= 15)
header_label.pack(side="top", pady=15)

input_label= Label(window, text="Enter City",font=("Arial", 12))
input_label.pack()

input_entry = Entry(window, font=("Arial", 12), justify="center")
input_entry.pack(pady=20)

found_button = Button(window, text="Search", font=("Arial", 12), command=search)
found_button.pack()




ceviri = {
    "Sunny": "Güneşli",
    "Partly cloudy": "Parçalı bulutlu",
    "Cloudy": "Bulutlu",
    "Rain": "Yağmurlu",
    "Clear": "Açık",
    "Overcast": "Kapalı"
}


window.mainloop()