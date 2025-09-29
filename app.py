import streamlit as st

def calculate_flames(name1, name2):
 
    name1 = name1.lower().replace(" ", "")
    name2 = name2.lower().replace(" ", "")

    if not name1 or not name2:
        return "Please enter both names."

    list_name1 = list(name1)
    list_name2 = list(name2)

    for char in list_name1[:]:  
        if char in list_name2:
            list_name1.remove(char)
            list_name2.remove(char)

    total_count = len(list_name1) + len(list_name2)

    
    flames = ["Friends", "Lovers", "Affection", "Marriage", "Enemies", "Siblings"]
    
    # Calculate the result
    while len(flames) > 1:

        split_index = (total_count % len(flames)) - 1
        
        if split_index >= 0:
            flames = flames[split_index + 1:] + flames[:split_index]
        else:
          
            flames = flames[:-1]

    return f"The relationship is: {flames[0]}"


st.title("F L A M E S  :red[❤️]")

st.markdown("""
<div style="background-color:#f7868c; padding:10px; border-radius:10px;">
    Enter two names below to find out their FLAMES relationship!
</div>
""", unsafe_allow_html=True)

st.write(" ") # Add some space

name1_input = st.text_input("Name 1")
name2_input = st.text_input("Name 2")

if st.button("Calculate FLAMES"):
    result = calculate_flames(name1_input, name2_input)
    st.info(result)
    st.balloons()

st.markdown("---")

