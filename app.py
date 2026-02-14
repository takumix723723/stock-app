from flask import Flask, request, jsonify
from flask_cors import CORS
import yfinance as yf

app = Flask(__name__)
CORS(app)  # ← これ重要（エラー防止）

@app.route("/stock")
def get_stock():
    try:
        symbol = request.args.get("symbol")

        # 日本株なら .T をつける
        if symbol.isdigit():
            symbol = symbol + ".T"

        stock = yf.Ticker(symbol)
        data = stock.history(period="1d")

        if data.empty:
            return jsonify({"error": "データなし"})

        price = float(data["Close"].iloc[-1])
        open_price = float(data["Open"].iloc[-1])

        change = price - open_price
        percent = (change / open_price) * 100

        return jsonify({
            "price": round(price, 2),
            "change": round(change, 2),
            "percent": round(percent, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)