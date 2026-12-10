import tkinter as tk
from tkinter import *

class StockSymbolDoc:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Symbol Documentation")
        self.root.resizable(False, False)
        self.root.geometry("600x550")

        self.create_widgets()

    def create_widgets(self):
        #----------Header Section------------------------------------
        header_frame = tk.Frame(self.root, bg="#19283F", height=100)
        header_frame.pack(fill=X)

        header_title = tk.Label(header_frame, text="📈 Stock Symbol Documentation", font=("Arial", 24, "bold"), fg="white", bg="#19283F")
        header_title.pack(pady=20)
        header_subtitle = tk.Label(header_frame, text="List of Stock Symbols and their Descriptions", font=("Arial", 10), fg="white", bg="#19283F")
        header_subtitle.pack(pady=1)

        #---------Main Content Section-------------------------------------------------#
        main_frame = tk.Frame(self.root, bg="#A8DAD4")
        main_frame.pack(fill=BOTH, expand=True)

        #---------1. Documentation Section under Main Content Section----------
        doc_frame = tk.Frame(main_frame, bg="#A8DAD4", pady=20)
        doc_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

        scrollbar = tk.Scrollbar(doc_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        doc_text = tk.Text(
            doc_frame,
            font=("Arial", 12),
            wrap=WORD,
            yscrollcommand=scrollbar.set,
        )
        doc_text.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.config(command=doc_text.yview)

        # Insert documentation content here
        documentation_content = """
        Stock Symbol Documentation
        ---------------------------
        1. AAPL: Apple Inc.
        2. MSFT: Microsoft Corporation
        3. GOOGL: Alphabet Inc. (Google)
        4. AMZN: Amazon.com, Inc.
        5. TSLA: Tesla, Inc.
        6. INFY.BSE: Infosys Limited (BSE)
        7. TCS.BSE: Tata Consultancy Services Limited (BSE)
        8. RELIANCE.BSE: Reliance Industries Limited (BSE)
        9. HDFCBANK.BSE: HDFC Bank Limited (BSE)
        10. ICICIBANK.BSE: ICICI Bank Limited (BSE)
        """
        doc_text.insert(END, documentation_content.strip())
        doc_text.config(state=DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    StockSymbolDoc(root)
    root.mainloop()