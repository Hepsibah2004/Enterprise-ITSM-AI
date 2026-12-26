import streamlit as st
from supabase import create_client


@st.cache_resource
def get_supabase_client():

    url = st.secrets["SUPABASE_URL"]
    key = st.secrets["SUPABASE_KEY"]

    return create_client(url, key)


def initialize_database():

    try:
        client = get_supabase_client()

        client.table("tickets").select(
            "ticket_id"
        ).limit(1).execute()

    except Exception as error:
        raise RuntimeError(
            f"Supabase database connection failed: {error}"
        )
