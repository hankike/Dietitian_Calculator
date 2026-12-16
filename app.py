import streamlit as st
import calculations as calc

# Page Configuration
st.set_page_config(
    page_title="Adjusted Body Weight Calculator",
    layout="centered"
)

# Application Title
st.title("Adjusted Body Weight Calculator")
st.write("Calculate adjusted body weight using current body weight, gender, and height")

# User inputs
gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

height = st.text_input(
    "Height",
    options=range(60, 79),
    format_func=lambda x: f"{x // 12}'{x % 12}\""
)

current_weight = st.number_input(
    "Current Body Weight (lbs)",
    min_value=0.0,
    value=150.0,
    step=1.0
)

# Calculate button
if st.button("Calculate", type="primary"):

    # Convert height into inches
    height_inches = calc.convert_height(height)

    if height_inches is None:
        st.error("You forgot the height bruh.")

    else:
        # Calculate ideal body weight
        ibw = calc.ideal_body_weight(gender, height_inches)

        if isinstance(ibw, str):
            st.warning(ibw)

        else:
            # Calculate adjusted body weight
            abw = calc.adjusted_body_weight(
                current_weight,
                ibw
            )

            abw_kg = abw / 2.2

            # Display results
            st.divider()
            st.subheader("Results")

            col1, col2 = st.columns(2)

            col1.metric(
                "Ideal Body Weight",
                f"{ibw:.2f} lbs"
            )

            col2.metric(
                "Adjusted Body Weight (in kgs)",
                f"{abw:.2f} kgs"
            )
