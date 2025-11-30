import streamlit as st
import poject1

st.title("Restaurant Menu & Name Generator")

cuisine = st.sidebar.selectbox("pick a cuisine", ["Italian", "Chinese", "Indian", "Mexican", "French"])

if cuisine:
    response = poject1.chain.invoke({'cuisine': cuisine})
    st.header(response['restaurant_name'])
    menu_items = response['menu_items'].split(',')
    st.subheader("Menu Items")
    for item in menu_items:
        st.write(f"- {item.strip()}")
   
