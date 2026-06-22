import serpapi
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


def compare_price(name):
    params = {
        "engine": "google_shopping",
        "q": name,
        "api_key": "729973045993a35dc556976615ba95e08a17c8fbd108bcd01d5106a03c94aae5",
        "gl": "in"
    }
    search = serpapi.search(params)
    shopping_results = search["shopping_results"]

    return shopping_results


col1,col2=st.columns(2)

with col1:
    st.image("Price.jpg",width=200)

with col2:
    st.header("Price Comparison System")

st.sidebar.title("Enter name of product:")

name=st.sidebar.text_input("Enter name here:")
options=st.sidebar.text_input("Enter number of options:")
company_list=[]
price_list=[]
if name is not None:
    if st.sidebar.button("Compare Price"):
        shopping_results=compare_price(name)
        lowest_price=float(shopping_results[0].get('price')[1:].replace(",",""))
        lowest_price_index=0
        st.sidebar.image(shopping_results[0].get('thumbnail'),width=200)
        for i in range(int(options)):
            current_price = float(shopping_results[i].get('price')[1:].replace(",",""))
            company_list.append(shopping_results[i].get('source'))
            price_list.append(float(shopping_results[i].get('price')[1:].replace(",","")))

            st.title(f"Option{i+1}")
            col1,col2=st.columns(2)

            col1.write("Company")
            col2.write(shopping_results[i].get('source'))

            col1.write("Title")
            col2.write(shopping_results[i].get('title'))

            col1.write("Price")
            col2.write(shopping_results[i].get('price'))

            url=shopping_results[i].get('product_link')

            col1.write("Buy Link")
            col2.link_button("Link",url)
            "________________________________________________________________________"

            if current_price < lowest_price:
                lowest_price = current_price
                lowest_price_index = i

        st.title(f"Best Option")

        col1, col2 = st.columns(2)

        col1.write("Company")
        col2.write(shopping_results[lowest_price_index].get('source'))

        col1.write("Title")
        col2.write(shopping_results[lowest_price_index].get('title'))

        col1.write("Price")
        col2.write(shopping_results[lowest_price_index].get('price'))

        url = shopping_results[lowest_price_index].get('product_link')

        col1.write("Buy Link")
        col2.link_button("Link",url)

        df=pd.DataFrame(price_list,company_list)
        st.title("Chart Comparison")
        st.bar_chart(df)

        fig,ax=plt.subplots()
        ax.pie(price_list,labels=company_list,shadow=True)
        st.pyplot(fig)

