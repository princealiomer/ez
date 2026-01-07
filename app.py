import streamlit as st
import requests
import json
import csv
import io

st.title("Ezoic Sellers JSON to CSV Converter")

st.write("Enter the URL of the `sellers.json` file you want to convert to CSV.")

url = st.text_input("Sellers JSON URL", placeholder="https://example.com/sellers.json")

if st.button("Fetch and Convert"):
    if url:
        try:
            with st.spinner("Fetching data..."):
                response = requests.get(url)
                response.raise_for_status()
                
            data = json.loads(response.text)
            
            if 'sellers' in data:
                # Create an in-memory CSV buffer
                csv_buffer = io.StringIO()
                writer = csv.writer(csv_buffer)
                
                # Write headers
                headers = ['seller_id', 'seller_type', 'name', 'domain']
                writer.writerow(headers)
                
                # Write data rows (Fixed order to match headers)
                count = 0
                for seller in data['sellers']:
                     # Handle missing keys gracefully just in case
                    seller_id = seller.get('seller_id', '')
                    seller_type = seller.get('seller_type', '')
                    name = seller.get('name', '')
                    domain = seller.get('domain', '')
                    
                    writer.writerow([seller_id, seller_type, name, domain])
                    count += 1
                
                st.success(f"Successfully processed {count} sellers!")
                
                # Provide download button
                st.download_button(
                    label="Download sellers.csv",
                    data=csv_buffer.getvalue(),
                    file_name="sellers.csv",
                    mime="text/csv"
                )
            else:
                st.error("Invalid JSON format: 'sellers' key not found.")
                
        except requests.exceptions.RequestException as e:
            st.error(f"Error fetching URL: {e}")
        except json.JSONDecodeError:
            st.error("Error decoding JSON. Please ensure the URL points to a valid JSON file.")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")
    else:
        st.warning("Please enter a URL.")
