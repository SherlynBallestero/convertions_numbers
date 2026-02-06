import streamlit as st

# Hex-to-decimal converter for IP or MAC segments.
# Handles 2-digit hex parts like "AB", "3A".

def hex_to_decimal(hex_part: str) -> int:
    """
    Converts a 2-digit hex string to decimal.
    Returns -1 if invalid.
    """
    hex_part = hex_part.upper()
    if len(hex_part) != 2:
        return -1
    
    translator = "0123456789ABCDEF"
    first_digit = translator.find(hex_part[0])
    second_digit = translator.find(hex_part[1])
    
    if first_digit == -1 or second_digit == -1:
        return -1
    
    return first_digit * 16 + second_digit

# Set up the page configuration.
st.set_page_config(
    page_title="Hex to Decimal Converter",
    page_icon="🔢",
    layout="centered",
    initial_sidebar_state="collapsed"
)



# Main app container.
with st.container():
    st.markdown("<h1>Hex to Decimalr</h1>", unsafe_allow_html=True)
    st.markdown("Enter hex numbers separated by dots, e.g., 'AB.3A.F5'. Each part must be exactly 2 hex digits (0-9, A-F).")
    
    hex_input = st.text_input(
        '',
        placeholder='Example: AB.3A.F5',
        key='hex_input',
        help="Supports 0-9, A-F (case-insensitive). Each segment must be 2 digits."
    )
    
    # Center the button.
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        convert_button = st.button('Convert')
    
    if convert_button:
        if hex_input:
            parts = hex_input.upper().split('.')
            result_parts = []
            error_found = False
            
            for part in parts:
                decimal = hex_to_decimal(part)
                if decimal == -1:
                    st.error('Invalid hex part. Ensure each is exactly 2 digits (0-9, A-F).')
                    error_found = True
                    break
                result_parts.append(str(decimal))
            
            if not error_found:
                result = '.'.join(result_parts)
                st.success(f'Decimal result: {result}')
        else:
            st.warning('Please enter a hex value.')
    
    st.markdown("</div>", unsafe_allow_html=True)