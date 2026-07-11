import streamlit as st
import pandas as pd

from database.teacher_db import get_all_teachers


def show_view_teachers():

    st.header("👨‍🏫 View Teachers")

    teachers = get_all_teachers()

    if not teachers:

        st.info("No teachers found.")

        return

    df = pd.DataFrame(

        teachers,

        columns=[

            "Teacher ID",

            "Name",

            "Department",

            "Email",

            "Phone",

            "Designation"

        ]

    )

    search = st.text_input(
        "🔍 Search Teacher"
    )

    if search:

        df = df[
            df["Name"].str.contains(
                search,
                case=False
            )
            |
            df["Email"].str.contains(
                search,
                case=False
            )
        ]

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )

    st.success(

        f"Total Teachers : {len(df)}"

    )