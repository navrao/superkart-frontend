import streamlit as st
import pandas as pd
import requests

st.title("SuperKart Sales Forecast")
st.write("Predict the sales revenue of a product at a SuperKart store.")

# URL of the backend service, replace with the backend Codespace's forwarded URL
# for example: https://<codespace-name>-7860.app.github.dev
BACKEND_URL = "https://<your-backend-codespace-url>"

tab1, tab2 = st.tabs(["Single Prediction", "Batch Prediction"])

with tab1:
    st.subheader("Enter product and store details")

    product_weight = st.number_input("Product Weight", min_value=0.0, value=12.5)
    product_sugar_content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
    product_allocated_area = st.number_input("Product Allocated Area", min_value=0.0, max_value=1.0, value=0.03)
    product_mrp = st.number_input("Product MRP", min_value=0.0, value=140.0)
    store_size = st.selectbox("Store Size", ["High", "Medium", "Small"])
    store_location_city_type = st.selectbox("Store Location City Type", ["Tier 1", "Tier 2", "Tier 3"])
    store_type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Departmental Store", "Food Mart"])
    product_id_char = st.selectbox("Product Id Char", ["FD", "DR", "NC"])
    store_age_years = st.number_input("Store Age Years", min_value=0, value=15)
    product_type_category = st.selectbox("Product Type Category", ["Perishables", "Non Perishables"])

    if st.button("Predict Sales"):
        payload = {
            "Product_Weight": product_weight,
            "Product_Sugar_Content": product_sugar_content,
            "Product_Allocated_Area": product_allocated_area,
            "Product_MRP": product_mrp,
            "Store_Size": store_size,
            "Store_Location_City_Type": store_location_city_type,
            "Store_Type": store_type,
            "Product_Id_char": product_id_char,
            "Store_Age_Years": store_age_years,
            "Product_Type_Category": product_type_category,
        }
        response = requests.post(f"{BACKEND_URL}/predict", json=payload)
        if response.status_code == 200:
            result = response.json()["Product_Store_Sales_Total"]
            st.success(f"Predicted Product Store Sales Total: {result:.2f}")
        else:
            st.error("Prediction failed, please check the backend Codespace is running")

with tab2:
    st.subheader("Upload a CSV file for batch prediction")
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

    if uploaded_file is not None:
        st.dataframe(pd.read_csv(uploaded_file).head())
        uploaded_file.seek(0)
        if st.button("Run Batch Prediction"):
            files = {"file": uploaded_file}
            response = requests.post(f"{BACKEND_URL}/predict_batch", files=files)
            if response.status_code == 200:
                results = pd.read_json(response.text)
                st.dataframe(results)
                st.download_button(
                    "Download Predictions",
                    results.to_csv(index=False),
                    "superkart_predictions.csv",
                )
            else:
                st.error("Batch prediction failed, please check the backend Codespace is running")
