import streamlit as st
import random

st.title("The Awesome Number Generator")

st.button("Generate a random number 1-10")

st.text("Random number: "+ str(random.randint(1,10)))