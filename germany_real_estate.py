import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

# --- Data Setup ---
st.set_page_config(page_title="Germany Real Estate Forecast", layout="wide")

st.title("🏡 Germany Real Estate Price Forecast")
st.markdown("Compare property prices across major German cities and forecast future trends until 2030.")

# Base data for 2025
data = {
    'City': ['Munich', 'Berlin', 'Frankfurt', 'Hamburg', 'Cologne', 'Stuttgart', 'Düsseldorf', 'Leipzig', 'Essen', 'Dortmund'],
    'Price_2025': [8476, 5451, 6116, 5560, 4836, 4527, 4583, 3014, 2453, 2431]
}
df = pd.DataFrame(data)

# Forecast prices from 2026 to 2030
growth_rates = [0.035, 0.03, 0.03, 0.025, 0.025, 0.025]
for i, year in enumerate(range(2026, 2031)):
    df[f'Price_{year}'] = df[f'Price_{year-1}'] * (1 + growth_rates[i])

# --- Display Data ---
st.subheader("📊 Property Prices Table")
st.dataframe(df.set_index('City'))

# --- Bar Chart: 2025 Comparison ---
st.subheader("📍 Price Comparison by City (2025)")
fig1, ax1 = plt.subplots()
ax1.bar(df['City'], df['Price_2025'], color='skyblue')
ax1.set_ylabel("Price per m² (€)")
ax1.set_title("Real Estate Prices in 2025")
plt.xticks(rotation=45)
st.pyplot(fig1)

# --- Line Chart: Forecast for Selected City ---
st.subheader("🔮 Forecast for Selected City")
selected_city = st.selectbox("Choose a city", df['City'])
years = list(range(2025, 2031))
prices = df[df['City'] == selected_city].values[0][1:]

fig2, ax2 = plt.subplots()
ax2.plot(years, prices, marker='o', color='green')
ax2.set_title(f"Price Forecast for {selected_city}")
ax2.set_xlabel("Year")
ax2.set_ylabel("Price per m² (€)")
ax2.grid(True)
st.pyplot(fig2)

# --- Excel Summary Sheet ---
summary = pd.DataFrame({
    'Metric': ['Most Expensive City (2025)', 'Least Expensive City (2025)', 'Average Price (2025)', 'Price Gap (%)'],
    'Value': [
        df.loc[df['Price_2025'].idxmax(), 'City'],
        df.loc[df['Price_2025'].idxmin(), 'City'],
        round(df['Price_2025'].mean(), 2),
        f"{round((df['Price_2025'].max() - df['Price_2025'].min()) / df['Price_2025'].min() * 100, 2)}%"
    ]
})

# --- Excel Export ---
output = io.BytesIO()
with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
    df.to_excel(writer, index=False, sheet_name='Forecast')
    summary.to_excel(writer, index=False, sheet_name='Summary')
output.seek(0)

st.download_button(
    label="📥 Download Excel File",
    data=output,
    file_name='germany_real_estate_forecast.xlsx',
    mime='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
)

# --- Footer ---
st.markdown("---")
st.markdown("📌 This forecast is based on estimated annual growth rates and may vary with market conditions.")

# this link for streamlit (http://localhost:8501/)