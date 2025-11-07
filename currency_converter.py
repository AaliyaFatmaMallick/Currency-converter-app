import streamlit as st
import requests

st.set_page_config(page_title="Currency Converter", page_icon="💱", layout="centered")

st.title("💱 Currency Converter")
st.write("Convert any currency using live exchange rates (powered by Frankfurter API).")

# -------------------- FETCH CURRENCY CODES --------------------
@st.cache_data
def get_currencies():
    url = "https://api.frankfurter.app/currencies"
    res = requests.get(url)
    return res.json()

currencies = get_currencies()
currency_codes = sorted(currencies.keys())

# -------------------- INPUT SECTION --------------------
col1, col2 = st.columns(2)
with col1:
    from_currency = st.selectbox("From Currency", currency_codes, index=currency_codes.index("USD"))
with col2:
    to_currency = st.selectbox("To Currency", currency_codes, index=currency_codes.index("INR"))

amount = st.number_input("Enter amount:", min_value=0.0, format="%.2f")

# -------------------- CONVERT FUNCTION --------------------
def convert(amount, from_currency, to_currency):
    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}"
    res = requests.get(url)
    data = res.json()
    if "rates" in data and to_currency in data["rates"]:
        return data["rates"][to_currency]
    else:
        return None

# -------------------- CONVERT BUTTON --------------------
if st.button("Convert"):
    if amount == 0:
        st.warning("Please enter an amount greater than 0.")
    elif from_currency == to_currency:
        st.info("Both currencies are the same — no conversion needed.")
    else:
        result = convert(amount, from_currency, to_currency)
        if result:
            st.success(f"{amount} {from_currency} = {result:.2f} {to_currency}")
        else:
            st.error("Conversion failed. Try again later.")

# -------------------- FOOTER --------------------
st.markdown(
    """
    <hr>
    <p style='text-align: center; color: gray;'>
    Made with ❤️ using Streamlit | Data from <a href='https://www.frankfurter.app' target='_blank'>Frankfurter API</a>
    </p>
    """,
    unsafe_allow_html=True,
)