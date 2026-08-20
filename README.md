# NLP support chatbot

A small offline support-bot example using TF-IDF features and a logistic-regression intent
classifier.

There is no API key and no external model required.

## Try it

```bash
pip install -r requirements.txt
python src/chatbot.py
```

Type `quit` to leave the chat.

The training examples are intentionally short. For a real support system, the intent dataset
would need many more examples and would normally be maintained separately from the code.

## Project layout

- `src/chatbot.py` contains the intent model and response mapping
- `src/chat_ui.py` contains the desktop chat interface

## Desktop UI

```bash
python src/chat_ui.py
```

The classifier is deliberately small and offline. A production version would
need a larger labelled support dataset, confidence handling and monitoring.
