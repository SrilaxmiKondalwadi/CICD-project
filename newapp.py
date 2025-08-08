import streamlit as st
import requests
st.title("🎓Pass/Fail  Predictor")
st.write("Enter marks for 3 subjects to predict wheather the student will Pass or Fail")

#input fields
mark1 = st.number_input("Maths Marks", min_value=0,max_value=100,value=50)
mark2 = st.number_input("Science Marks", min_value=0,max_value=100,value=50)
mark3 = st.number_input("English Marks", min_value=0,max_value=100,value=50)
features = [mark1,mark2,mark3]

#Button event to check the predicted result
if st.button("button"):
    response=requests.post('http://127.0.0.1:8000/predict', json={'features':features})
    if response.status_code==200:
        prediction=response.json().get('prediction')
        st.write(f"The Model Prediction",{'Pass' if prediction==1 else 'Fail'})
    else:
        print("Prediction error")