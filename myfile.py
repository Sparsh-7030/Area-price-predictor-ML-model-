
import pickle
import streamlit as st
model1 = pickle.load(open("mymodel.pkl","rb"))
def model_deploy():
    st.title("Area Price Prediction")
    area=st.number_input("Enter Your Area : ")
    predi = st.button("Predict")

    if predi:
        x = model1.predict([[area]])
        st.write("Price of area is :",x[0])
model_deploy()