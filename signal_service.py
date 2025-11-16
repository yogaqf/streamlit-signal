import yfinance as yf
import pandas as pd

# ==== DEFINISI GROUPS ====

gold = ["GC=F"]
major = ["AUDUSD=X","EURUSD=X","GBPUSD=X","NZDUSD=X","USDCAD=X","USDCHF=X","USDJPY=X"]
crypto = ["BTC-USD","ETH-USD","BNB-USD","SOL-USD","SHIB-USD"]
jpy = ["GBPJPY=X","EURJPY=X","AUDJPY=X","NZDJPY=X","CHFJPY=X","CADJPY=X"]
eur = ["EURGBP=X","EURAUD=X","EURNZD=X","EURCAD=X","EURCHF=X"]
gbp = ["GBPAUD=X","GBPNZD=X","GBPCAD=X","GBPCHF=X"]
aud = ["AUDNZD=X","AUDCAD=X","AUDCHF=X"]
nzd = ["NZDCAD=X","NZDCHF=X"]
chf = ["CADCHF=X"]

exotic = jpy + eur + gbp + aud + nzd + chf

GROUP_MAP = {
    "GOLD": gold,
    "MAJOR": major,
    "CRYPTO": crypto,
    "EXOTIC": exotic
}

pair_names = {
    "GC=F": "GOLD",
    "BTC-USD": "Bitcoin",
    "ETH-USD": "Ethereum",
    "BNB-USD": "BNB",
    "SOL-USD": "Solana",
    "SHIB-USD": "Shiba Inu",
}


# ==== FUNGSI UTAMA ====

def get_signals(day, groups):

    selected_pairs = []
    for g in groups:
        selected_pairs += GROUP_MAP[g]

    dfs = {}

    for ticker in selected_pairs:
        data = yf.download(ticker, period="1y", auto_adjust=False)

        data['Daily Range'] = data['High'] - data['Low']
        data['NR4'] = data['Daily Range'] == data['Daily Range'].rolling(4).min()
        data['NR7'] = data['Daily Range'] == data['Daily Range'].rolling(7).min()

        data['Signal'] = '-'
        data.loc[data['NR4'], 'Signal'] = 'NR4'
        data.loc[data['NR7'], 'Signal'] = 'NR7'
        data.loc[data['NR4'] & data['NR7'], 'Signal'] = 'NR4 & NR7'

        name = pair_names.get(ticker, ticker)

        dfs[name] = data[['Signal']]

    tabel = pd.concat(dfs, axis=1)
    tabel.columns = [c[0].replace("=X", "") for c in tabel.columns]

    # Buang level kedua "Signal"
    if isinstance(tabel.columns, pd.MultiIndex):
        tabel.columns = tabel.columns.get_level_values(0)

    # ambil n hari terakhir
    tabel = tabel.tail(day).fillna('holiday')
    tabel = tabel.sort_index(ascending=False)
    tabel.index = tabel.index.strftime('%Y-%m-%d')

    return tabel

def color_signal(val):
    if val == "NR4":
        return "background-color: lightblue; color: black;"   # kuning lembut
    elif val == "NR7":
        return "background-color: #6ecbff; color: black;"   # biru soft
    elif val == "NR4 & NR7":
        return "background-color: orange; color: white;"   # merah soft
    elif val == 'holiday':
        return 'color: red; font-style: italic;'
    return ""


