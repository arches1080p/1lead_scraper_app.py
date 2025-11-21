import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="Lead Scraper", layout="centered")

st.title("Simple Lead Scraper App (Demo Version)")

st.write("""
⚠️ **Important Notice:** Scraping Google Maps, Google Search, Yelp, and Facebook directly violates their Terms of Service.  
This demo app uses placeholder scraping functions.  
To scrape legally, you must use **official APIs** or **third‑party compliant data providers**.
""")

def fake_scrape(keyword, location):
    time.sleep(1)  # simulate work
    return [
        {"company": f"{keyword} Co. 1", "contact": "(555) 123‑4567", "email": "info1@example.com"},
        {"company": f"{keyword} Co. 2", "contact": "(555) 987‑6543", "email": "info2@example.com"}
    ]

st.subheader("Inputs")
keywords = st.text_area("Enter keywords (one per line):", "construction\ncontractor")
location = st.text_input("Enter location to scrape (e.g., Boston, MA)")

if st.button("Scrape All Targets"):
    if not keywords.strip() or not location.strip():
        st.error("Please enter keywords and location.")
    else:
        kw_list = [k.strip() for k in keywords.split("\n") if k.strip()]
        all_results = []

        with st.spinner("Scraping... please wait"):
            for kw in kw_list:
                data = fake_scrape(kw, location)
                for entry in data:
                    entry["keyword"] = kw
                    entry["location"] = location
                all_results.extend(data)

        df = pd.DataFrame(all_results)
        st.success("Scraping completed!")
        st.dataframe(df)

        # Download Excel
        excel_file = "leads.xlsx"
        df.to_excel(excel_file, index=False)
        with open(excel_file, "rb") as f:
            st.download_button("Download Excel File", data=f, file_name="leads.xlsx")
