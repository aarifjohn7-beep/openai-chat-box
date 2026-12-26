"""OpenAI Chat Box - a simple Gen AI chat app built with Streamlit.

Run:
    pip install -r requirements.txt
    streamlit run app.py

Set OPENAI_API_KEY in your environment (or .streamlit/secrets.toml) to use
the real OpenAI API. Without a key, the app runs in demo mode so the UI can
still be shown and tested.
"""
import os

import streamlit as st

SYSTEM_PROMPT = "You are a helpful AI assistant. Answer clearly and simply."
DEFAULT_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")


def get_api_key() -> str:
    key = os.getenv("OPENAI_API_KEY", "")
    if key:
        return key
    try:
        return st.secrets.get("OPENAI_API_KEY", "")
    except Exception:
        return ""


def demo_reply(user_text: str) -> str:
    return (
        "Demo mode: no OpenAI API key is set yet, so this is a sample reply. "
        f"You asked: \"{user_text}\". Add OPENAI_API_KEY and restart the app "
        "to get real AI answers."
    )


def ai_reply(messages: list[dict], api_key: str, model: str = DEFAULT_MODEL) -> str:
    if not api_key:
        return demo_reply(messages[-1]["content"])
    from openai import OpenAI

    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
    )
    return response.choices[0].message.content or ""


def main() -> None:
    st.set_page_config(page_title="OpenAI Chat Box", page_icon="🤖")
    st.title("🤖 OpenAI Chat Box")
    st.caption("Ask anything. Powered by the OpenAI API.")

    api_key = get_api_key()
    if not api_key:
        st.info("Demo mode: set OPENAI_API_KEY to enable real AI replies.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Type your question here..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    reply = ai_reply(st.session_state.messages, api_key)
                except Exception as exc:  # show a friendly error, not a crash
                    reply = f"Sorry, something went wrong: {exc}"
            st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

    if st.sidebar.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()


if __name__ == "__main__":
    main()
