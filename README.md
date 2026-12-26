# OpenAI Chat Box

A simple Gen AI chat application built with Python, Streamlit and the OpenAI API.
Type a question in the chat box and the AI replies, keeping the conversation
history like ChatGPT.

## Features
- Chat interface with message history
- Real AI replies through the OpenAI API
- Demo mode when no API key is set, so the UI can be shown anywhere
- Clear chat button
- Friendly error message instead of a crash

## Tech stack
- Python
- Streamlit (web UI)
- OpenAI API (`openai` Python library)

## How to run
```bash
pip install -r requirements.txt
export OPENAI_API_KEY=your_openai_api_key_here
streamlit run app.py
```
On Windows PowerShell: `$env:OPENAI_API_KEY="your_openai_api_key_here"`

The model can be changed with the `OPENAI_MODEL` environment variable
(default: `gpt-4o-mini`).

## How it works
1. The user types a question in `st.chat_input`.
2. The question is added to the conversation history in `st.session_state`.
3. The full history is sent to the OpenAI chat completions API with a system
   prompt, so the AI remembers the context of the chat.
4. The AI reply is shown in the chat box and saved to the history.

## Future work
- Streaming replies word by word
- Voice input and output
- Upload a PDF and ask questions about it (RAG)
- User login and saved chat history
