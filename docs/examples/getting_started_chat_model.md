# Getting started: your first chat model call

This short, self-contained example walks through calling a chat model with
LangChain. It expands on the Quickstart in the root `README.md` with a couple of
common variations you are likely to need in a real application.

> [!NOTE]
> This example was drafted with AI assistance (GitHub Copilot) and reviewed by a
> human before submission.

## 1. Install

```bash
uv add langchain
```

## 2. Set your provider API key

Most providers read their key from an environment variable. For OpenAI:

```bash
export OPENAI_API_KEY="sk-..."      # macOS / Linux
setx OPENAI_API_KEY "sk-..."        # Windows (PowerShell / cmd)
```

## 3. Make a single call

```python
from langchain.chat_models import init_chat_model

# `init_chat_model` returns a provider-agnostic chat model instance.
model = init_chat_model("openai:gpt-5.5")

result = model.invoke("Explain what LangChain is in one sentence.")
print(result.content)
```

## 4. Send a multi-turn conversation

Chat models accept a list of messages so you can provide a system instruction and
prior turns:

```python
from langchain_core.messages import HumanMessage, SystemMessage

messages = [
    SystemMessage("You are a concise assistant. Answer in one sentence."),
    HumanMessage("What is a vector store used for?"),
]

result = model.invoke(messages)
print(result.content)
```

## 5. Stream the response

For a better user experience, stream tokens as they are generated:

```python
for chunk in model.stream("List three benefits of streaming responses."):
    print(chunk.content, end="", flush=True)
```

## 6. Swap providers without changing your code

Because `init_chat_model` is provider-agnostic, switching models is a one-line
change:

```python
# From OpenAI...
model = init_chat_model("openai:gpt-5.5")

# ...to Anthropic, keeping the rest of your code identical.
model = init_chat_model("anthropic:claude-sonnet-4-5")
```

## Next steps

- Read the [conceptual overview](https://docs.langchain.com/oss/python/langchain/overview)
- Explore [integrations](https://docs.langchain.com/oss/python/integrations/providers/overview)
  for other model providers
- Learn about [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)
  for building controllable agent workflows
