import streamlit as st
from gpa import gpa_level
st.title("Same GPA Level?")
a=st.number_input("Enter first GPA:",value=3.0,step=0.1)
b=st.number_input("Enter second GPA:",value=3.0,step=0.1)
if st.button("Compare"):
 x=gpa_level(a);y=gpa_level(b)
 st.write(f"For GPA {a:.3f} Result: **{x}**")
 st.write(f"For GPA {b:.3f} Result: **{y}**")
 if x==y:
  st.success("Same level")
 else:
  st.warning("Different level")
