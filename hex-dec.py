
import streamlit as st

#this is only for hex ips or macs, 2b at the time like AC, 78..

def hexadecimal(decimalNumber:str):
    firts=convert(decimalNumber[len(decimalNumber)-2])
    last=convert(decimalNumber[len(decimalNumber)-1])
    if firts==-1 or last==-1:
        return -1
    else:
        return firts*16 + last

def convert(number:str):
    traslatorLetter=["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F"]
    if number in traslatorLetter:
        print('in')
        return traslatorLetter.index(number)
    
    else:
        print('no')
        return -1

    



# Application title
st.title('Hexadecimal to Decimal Converter')

# User input
hex_input = st.text_input('Enter a hexadecimal number (e.g. AC, 78):')

# Convert button
if st.button('Convert'):
    if hex_input:
        result = hexadecimal(hex_input)
        if result == -1:
            st.error('Invalid hexadecimal number.')
        else:
            st.success(f'The decimal number is: {result}')
    else:
        st.warning('Please enter a hexadecimal number.')




