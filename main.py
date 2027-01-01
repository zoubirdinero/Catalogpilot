import streamlit as st

st.set_page_config(
    page_title="CatalogPilot",
    page_icon="🛍️",
    layout="wide"
)

st.title("🚀 CatalogPilot")
st.subheader("Your AI-Powered Product Catalog Assistant")

st.write(
    "Welcome to CatalogPilot! "
    "Manage, optimize and translate your product catalogs "
    "for Shopify and WooCommerce."
)

st.divider()

st.header("📦 Product Information")

product_name = st.text_input("Product Name")
product_description = st.text_area("Product Description")

language = st.selectbox(
    "Choose Translation Language",
    ["English", "French", "Arabic", "Spanish", "German"]
)

if st.button("Optimize Product"):
    if product_name and product_description:
        st.success("Your product information is ready!")
        st.write("### Product:", product_name)
        st.write("### Description:", product_description)
        st.write("### Language:", language)
    else:
        st.warning("Please enter product name and description.")
