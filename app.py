from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_KEY = '0e5d6110621ef5aa22c6a4e6'
BASE_URL = 'https://v6.exchangerate-api.com/v6/{}/pair/{}/{}'

@app.route('/', methods=['POST'])
def index():
    try:
        data = request.get_json(force=True)
        print("📩 Received data:", data)

        amount = data['queryResult']['parameters']['unit-currency']['amount']
        source_currency = data['queryResult']['parameters']['unit-currency']['currency']
        target_currency = data['queryResult']['parameters']['currency-name']

        print("💱 Source:", source_currency, "| Amount:", amount, "| Target:", target_currency)

        # API Request
        url = BASE_URL.format(API_KEY, source_currency.upper(), target_currency.upper())
        print("🌐 Requesting URL:", url)

        response = requests.get(url)
        exchange_data = response.json()
        print("🔁 API Response:", exchange_data)

        if exchange_data['result'] == 'success':
            rate = exchange_data['conversion_rate']
            converted = round(amount * rate, 2)
            result_text = f"{amount} {source_currency.upper()} is equal to {converted} {target_currency.upper()}."
        else:
            result_text = "Sorry, unable to fetch exchange rate at the moment."

    except Exception as e:
        print("❌ Error occurred:", e)
        result_text = "Something went wrong during conversion."

    return jsonify({"fulfillmentText": result_text})

if __name__ == "__main__":
    app.run(debug=True)
