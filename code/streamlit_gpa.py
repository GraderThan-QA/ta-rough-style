import streamlit as st
from gpa import gpa_level
st.title("GPA Level")
g=st.number_input("Enter GPA:",value=3.0,step=0.1)
if st.button("Get Level"):
 r=gpa_level(g)
 st.write(f"For GPA {g:.3f} Result: **{r}**")
