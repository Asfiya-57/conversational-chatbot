# Conversational Chatbot with Session Memory

## Project Overview

This project is a Python-based conversational chatbot that integrates with Google's Gemini API. The chatbot maintains conversation history during a live session, enabling it to remember previous user messages and generate context-aware responses.

## Objective

To build a conversational application that connects to a frontier Large Language Model (LLM) using an official SDK and maintains conversation memory through session-based chat history management.

## Features

* Integration with Gemini API using an official SDK
* In-memory conversation history storage
* Context-aware responses
* Multi-turn conversations
* Session state management
* Terminal-based chat interface

## Requirements

1. Connect to a frontier LLM using an official SDK API key.
2. Maintain an active in-memory list to store conversation history.
3. Append every user message to the history list.
4. Append every model response to the history list.
5. Send the complete conversation history with each API request.
6. Preserve context throughout the active session.

## Technologies Used

* Python
* Google Gemini API
* Google Generative AI SDK
* Visual Studio Code

## Project Structure

```text
chatbot_project/
│
├── app.py
├── README.md
└── requirements.txt
```

## How It Works

1. User enters a message.
2. The message is stored in the conversation history list.
3. The complete conversation history is sent to the Gemini model.
4. The model generates a response.
5. The response is stored in the conversation history.
6. The process repeats, preserving context throughout the session.

## Sample Interaction

```text
You: My name is Asfiya

Assistant: Nice to meet you, Asfiya.

You: I am studying Computer Science.

Assistant: That's great.

You: What is my name?

Assistant: Your name is Asfiya.
```

## Expected Outcome

The chatbot successfully remembers previous user inputs during a live session and generates relevant responses based on the stored conversation history.

## Author

Asfiya Irfan Basha
