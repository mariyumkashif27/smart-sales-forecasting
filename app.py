import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Smart Sales Forecasting", layout="wide")

@st.cache_data
def load(name, dates=False):
    return pd.read_csv(f"data/{name}.csv", parse_dates=["Date"] if dates else None)

hist   = load("historical_sales", dates=True)
test   = load("test_predictions", dates=True)
fc     = load("future_forecast", dates=True)
models = load("model_comparison")
insights = load("insights")["Insight"].tolist()

st.title("Smart Sales Forecasting & BI System")
st.caption("Walmart weekly store sales (2010-2012). Store-level forecasting only: "
           "the dataset has no product, price, promotion or inventory data.")

# Sidebar: choose one store or all stores
stores = ["All stores"] + sorted(hist["Store"].unique().tolist())
choice = st.sidebar.selectbox("Store", stores)
if choice != "All stores":
    hist, test, fc = (d[d["Store"] == choice] for d in (hist, test, fc))

h = hist.groupby("Date")["Weekly_Sales"].sum()
t = test.groupby("Date")[["Actual Sales", "Predicted Sales"]].sum()
f = fc.groupby("Date")["Forecast"].sum()

# Error numbers for the selection (calculated from the test file)
err  = (test["Predicted Sales"] - test["Actual Sales"]).abs()
wape = err.sum() / test["Actual Sales"].sum() * 100
c1, c2, c3 = st.columns(3)
c1.metric("Test WAPE (unseen weeks)", f"{wape:.2f}%")
c2.metric("Test MAE", f"{err.mean():,.0f}")
c3.metric("Next 12 weeks forecast", f"{f.sum():,.0f}")

tab1, tab2, tab3, tab4 = st.tabs(["Forecast", "Model test", "Model comparison", "Insights"])

with tab1:
    fig = go.Figure()
    fig.add_scatter(x=h.index, y=h.values, name="Actual")
    fig.add_scatter(x=f.index, y=f.values, name="Forecast")
    fig.update_layout(template="plotly_white", title=f"Sales history and 12-week forecast ({choice})")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig = go.Figure()
    fig.add_scatter(x=t.index, y=t["Actual Sales"], name="Actual")
    fig.add_scatter(x=t.index, y=t["Predicted Sales"], name="Predicted")
    fig.update_layout(template="plotly_white", title="Test period: actual vs predicted")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(test.round({"Actual Sales": 0, "Predicted Sales": 0, "Error": 0}), use_container_width=True)

with tab3:
    st.dataframe(models.round(2), use_container_width=True)
    st.caption("WAPE = total error as a percentage of total sales (lower is better). "
               "The baseline predicts 'same week last year'.")

with tab4:
    for line in insights:
        st.write(line)
    st.warning("The model under-predicts one-off spikes and uses no weather or economic inputs.")
