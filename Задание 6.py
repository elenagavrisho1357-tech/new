import tkinter as tk
from tkinter import ttk, messagebox
import requests


CRYPTO_CURRENCIES = {
    "BTC": ("Bitcoin", "bitcoin"),
    "ETH": ("Ethereum", "ethereum"),
    "BNB": ("Binance Coin", "binancecoin"),
    "SOL": ("Solana", "solana"),
    "XRP": ("Ripple", "ripple"),
    "ADA": ("Cardano", "cardano"),
    "DOGE": ("Dogecoin", "dogecoin"),
    "DOT": ("Polkadot", "polkadot"),
    "LTC": ("Litecoin", "litecoin"),
    "AVAX": ("Avalanche", "avalanche-2"),
}

def exchange():
    selected_ticker = crypto_combobox.get()
    if not selected_ticker:
        messagebox.showwarning("Внимание", "Выберите криптовалюту из списка!")
        return

    crypto_id = CRYPTO_CURRENCIES[selected_ticker][1]
    crypto_name = CRYPTO_CURRENCIES[selected_ticker][0]

    url = 'https://api.coingecko.com/api/v3/coins/markets'
    params = {"vs_currency": "usd",
        "ids": "bitcoin"}
    try:
        status_label.config(text="Загрузка данных...")
        root.update()

        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if crypto_id in data and "usd" in data[crypto_id]:
            price = data[crypto_id]["usd"]
            formatted_price = f"${price:,.2f}"

            # Очищаем таблицу и вставляем новую строку
            for row in tree.get_children():
                tree.delete(row)
            tree.insert("", "end", values=(crypto_name, selected_ticker, formatted_price))

            status_label.config(text=f"Курс {crypto_name} обновлён")
        else:
            messagebox.showerror("Ошибка", "Данные о курсе не найдены в ответе API.")
            status_label.config(text="Ошибка загрузки")

    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось загрузить данные: {e}")
        status_label.config(text="Ошибка загрузки")

root = tk.Tk()
root.title("Курсы криптовалют")
root.geometry("400x350")

sel_frame = tk.Frame(root)
sel_frame.pack(pady=10)

tk.Label(sel_frame, text='Выберите криптовалюту:', font=('Arial', 10)).pack(side="left",padx=5)

crypto_combobox = ttk.Combobox(sel_frame, values=list(CRYPTO_CURRENCIES.keys()), state="readonly", width=10)
crypto_combobox.pack(side="left", padx=5)
crypto_combobox.set("BTC")

btn_refresh = tk.Button(sel_frame, text="Получить курс", command=exchange, font=("Arial", 8))
btn_refresh.pack(side="left", padx=10)

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=10, pady=5)

columns = ("name", "symbol", "price")
tree = ttk.Treeview(frame, columns=columns, show="headings", height=3)

tree.heading("name", text="Название")
tree.heading("symbol", text="Тикер")
tree.heading("price", text="Цена (USD)")

tree.column("name", width=150, anchor="w")
tree.column("symbol", width=80, anchor="center")
tree.column("price", width=120, anchor="e")

scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

status_label = tk.Label(root, text="Выберите криптовалюту и нажмите 'Получить курс'", anchor="w", fg="gray")
status_label.pack(fill="x", padx=10, pady=5)

root.mainloop()