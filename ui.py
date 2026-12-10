import tkinter as tk
from tkinter import *

from api_client import get_stock_data, usd_to_inr
import matplotlib.pyplot as plt
from datetime import datetime
from threading import Thread
from manual import StockSymbolDoc

class StockMarketApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Market App")
        self.root.resizable(False, False)
        self.root.geometry("900x670")
        self.stock_history = None
        self.current_symbol = None
        self.show_graph_when_loaded = False

        self.create_widgets()

    def create_widgets(self):
        #----------Header Section------------------------------------
        header_frame = tk.Frame(self.root, bg="#19283F", height=100)
        header_frame.pack(fill=X)

        header_title = tk.Label(header_frame, text="📈 Stock Market Dashboard", font=("Arial", 24, "bold"), fg="white", bg="#19283F")
        header_title.pack(pady=20)
        header_subtitle = tk.Label(header_frame, text="Daily Stock Prices USD-INR Conversion", font=("Arial", 10), fg="white", bg="#19283F")
        header_subtitle.pack(pady=1)

        #---------Main Content Section-------------------------------------------------#
        main_frame = tk.Frame(self.root, bg="#A8DAD4")
        main_frame.pack(fill=BOTH, expand=True)

        #---------1. Search Section under Main Content Section----------
        search_frame = tk.Frame(main_frame, bg="#A8DAD4", pady=20)
        search_frame.place(x=70,y=10, width=800, height=65)

        search_label = tk.Label(search_frame, text="Enter Stock Symbol", font=("Arial", 14,"bold"),fg="#19283F", bg="#A8DAD4")
        search_label.grid(row=0,column=0,padx=10,pady=0)
        self.search_field = tk.Entry(search_frame, font=("Arial", 14,"bold"), bg="#F0F0F0")
        self.search_field.grid(row=0,column=1,padx=10,pady=0)
        self.search_field.bind("<Return>", lambda _event: self.fetch_data())
        self.search_button = tk.Button(search_frame, text="Fetch Data", font=("Arial",12,"bold"), fg="white", bg="#008064", activebackground="#00ce9a", activeforeground="white", command=self.fetch_data)
        self.search_button.grid(row=0,column=2,padx=10,pady=0)
        manual_button = tk.Button(search_frame, text="📖 View Stock Symbol", font=("Arial",12,"bold"), fg="white", bg="#008064", activebackground="#00ce9a", activeforeground="white", command=self.open_manual)
        manual_button.grid(row=0,column=3,padx=10,pady=0)

        #---------2. Text01 Section under Main Content Section----------
        text01_label = tk.Label(main_frame, text="Enter the Stock Symbol and click on Fetch Data", font=("Arial", 16,"bold"), fg="#19283F", bg="#A8DAD4")
        text01_label.place(x=200,y=80)

        #---------3. Table Section under Main Content Section-----------
        cards_frame = tk.Frame(main_frame, bg="#A8DAD4", height=300)
        cards_frame.place(x=340,y=130, width=350, height=200)
        
        self.open_price_label = self.create_card(cards_frame, "Open Price", 0, 0)
        self.close_price_label = self.create_card(cards_frame, "Close Price", 0, 1)
        self.high_price_label = self.create_card(cards_frame, "High Price", 1, 0)
        self.low_price_label = self.create_card(cards_frame, "Low Price", 1, 1)

        #---------4. Extra Information Section under Main Content Section----------
        extra_info_frame = tk.Frame(main_frame, bg="#FFFFFF", height=100, relief="raised", bd=2)
        extra_info_frame.place(x=240,y=350, width=450, height=60)

        self.date_label = tk.Label(extra_info_frame, text="Date: N/A", font=("Arial", 12), fg="black", bg="#FFFFFF")
        self.date_label.pack(side=LEFT, padx=10, pady=10)
        self.volume_label = tk.Label(extra_info_frame, text="Volume: N/A", font=("Arial", 12), fg="black", bg="#FFFFFF")
        self.volume_label.pack(side=LEFT, padx=10, pady=10)
        self.rate_label = tk.Label(extra_info_frame, text="USD-INR: N/A", font=("Arial", 12), fg="black", bg="#FFFFFF")
        self.rate_label.pack(side=LEFT, padx=10, pady=10)

        #---------5. View Stock Graph Button Section under Main Content Section----------
        graph_button = tk.Button(main_frame, text="📊 View Stock Graph", font=("Arial",12,"bold"), fg="white", bg="#008064", activebackground="#00ce9a", activeforeground="white", command=self.generate_graph)
        graph_button.place(x=350,y=450, width=200, height=40)

        #---------6. Status Text Section-------------------------------------------------#
        self.status_label = tk.Label(main_frame, text="Status: Waiting for user input", font=("Arial", 12), fg="#19283F", bg="#A8DAD4")
        self.status_label.place(x=200,y=520, width=500)


    def create_card(self, parent, title, row, column):
               card_frame = tk.Frame(parent, bg="#FFFFFF", width=250, height=100, relief="raised", bd=2)
               card_frame.grid(row=row, column=column, padx=10, pady=10)
   
               title_label = tk.Label(card_frame, text=title, font=("Arial", 12,"bold"), fg="black", bg="#FFFFFF")
               title_label.pack(pady=10)
   
               value_label = tk.Label(card_frame, text="N/A", font=("Arial", 14), fg="black", bg="#FFFFFF")
               value_label.pack(pady=5)
   
               return value_label 

    def fetch_data(self, show_graph=False):
        symbol = self.search_field.get().strip().upper()
        if not symbol:
            self.status_label.config(text="Status: Please enter a stock symbol")
            return
        self.show_graph_when_loaded = show_graph
        self.search_button.config(state=tk.DISABLED,text="Fetching...")
        self.status_label.config(text=f"Status: Fetching data for {symbol}...")
        Thread(target=self.load_data, args=(symbol,), daemon=True).start()

    def load_data(self, symbol):
        try:
            stock_data = get_stock_data(symbol)
            if not stock_data:
                self.root.after(0, self.show_error, "No data found for the given symbol")
                return
            inr_rate = usd_to_inr()
            self.root.after(0, self.show_data, stock_data, inr_rate, symbol)
        except Exception as e:
            self.root.after(0, self.show_error, str(e))
        finally:
            self.root.after(0, self.finish_fetch)

    def show_data(self, stock_data, inr_rate, symbol):
        self.stock_history = stock_data["history"]
        self.current_symbol = symbol
        self.open_price_label.config(text=stock_data["open"])
        self.close_price_label.config(text=stock_data["close"])
        self.high_price_label.config(text=stock_data["high"])
        self.low_price_label.config(text=stock_data["low"])
        self.date_label.config(text=f"Date: {stock_data['date']}")
        self.volume_label.config(text=f"Volume: {stock_data['volume']}")
        self.rate_label.config(text=f"USD-INR: {inr_rate}")
        self.status_label.config(text="Status: Data fetched successfully")
        if self.show_graph_when_loaded:
            self.show_graph_when_loaded = False
            self.plot_stock_history(symbol)

    def show_error(self, message):
        self.show_graph_when_loaded = False
        self.status_label.config(text=f"Status: Error fetching data: {message}")

    def finish_fetch(self):
        self.search_button.config(state=tk.NORMAL, text="Fetch Data")

    def generate_graph(self):
        symbol = self.search_field.get().strip().upper()
        if not symbol:
            self.status_label.config(text="Status: Enter a stock symbol before viewing its graph")
            return

        if self.current_symbol != symbol or not self.stock_history:
            self.fetch_data(show_graph=True)
            return

        self.plot_stock_history(symbol)

    def plot_stock_history(self, symbol):
        dates = sorted(self.stock_history)
        prices = [float(self.stock_history[date]["4. close"]) for date in dates]
        dates = [datetime.strptime(date, "%Y-%m-%d") for date in dates]

        plt.figure(figsize=(10, 5))
        plt.plot(dates, prices, marker="o")
        plt.title(f"{symbol} Daily Closing Prices")
        plt.xlabel("Date")
        plt.ylabel("Closing Price (USD)")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    
    def open_manual(self):
        manual_window = tk.Toplevel(self.root)
        StockSymbolDoc(manual_window)
