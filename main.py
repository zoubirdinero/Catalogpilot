
import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="CatalogPilot",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CatalogPilot")
st.subheader("Your AI-Powered Product Catalog Assistant")

st.write(
    "Create professional product descriptions "
    "and translate your products into multiple languages."
)

st.divider()

product_name = st.text_input(
    "Product Name",
    placeholder="Enter your product name"
)

product_description = st.text_area(
    "Product Description",
    placeholder="Enter your product description",
    height=150
)

languages = {
    "English": "en",
    "French": "fr",
    "Arabic": "ar",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Dutch": "nl",
    "Turkish": "tr",
    "Chinese": "zh-CN"
}

language = st.selectbox(
    "Choose translation language",
    list(languages.keys())
)

if st.button("✨ Optimize Product", use_container_width=True):

    if not product_name.strip() or not product_description.strip():
        st.warning("Please enter both product name and description.")

    else:
        with st.spinner("Optimizing your product..."):

            try:
                target = languages[language]

                title = product_name.strip()
                description = product_description.strip()

                # Translate title and description
                if target != "en":
                    title = GoogleTranslator(
                        source="auto", target=target
                    ).translate(title)

                    description = GoogleTranslator(
                        source="auto", target=target
                    ).translate(description)

                # Improve the product description
                optimized_description = (
                    f"{description.rstrip('.')}.\n\n"
                    "Designed for everyday use, this product "
                    "combines quality, comfort and practicality. "
                    "A great choice for customers looking for "
                    "reliability and convenience."
                )

                st.success("Your product information is ready!")

                st.markdown("### Product Title")
                st.write(title)

                st.markdown("### Optimized Description")
                st.write(optimized_description)

                st.markdown("### Language")
                st.write(language)

                st.markdown("### SEO Keywords")
                st.write(", ".join(title.lower().split()))

                st.download_button(
                    "📥 Download Product Information",
                    data=(
                        f"Product: {title}\n\n"
                        f"Description: {optimized_description}\n\n"
                        f"Language: {language}"
                    ),
                    file_name="catalogpilot_product.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(
                    "Translation service is temporarily unavailable. "
                    "Please try again later."
                )

st.divider()
st.caption("CatalogPilot | Built for Shopify & WooCommerce")
