This is a simple messenger application, made to showcase in a video the creation of a simpe messaging application that can receive messages and respond to them using a local ai model.

### What this application does?

This application uses the ollama to create a local ai assistant that can be used to chat with users. The users can send messages via providers, such as telegram, signal, whatsapp, etc. The application will receive the message and respond to it using the local ai model. The response will be sent back to the user via the same provider.

### How to setup Ollama?

Follow the instructions in the ollama website: https://ollama.com/download

### How to get a Telegram Bot Token?

Follow the instructions in the Telegram website: https://core.telegram.org/bots#3-bots

To make Telegram able to communicate with the router, you need to set the webhook. To do this, you need to expose the router to the internet. This can be done using ngrok, cloudflared, or any other tool that can expose a local server to the internet.

Once the router is exposed to the internet, you can set the webhook by making a POST request to the following URL:
```bash
https://api.telegram.org/bot<YOUR_TELEGRAM_BOT_TOKEN>/setWebhook?url=<YOUR_ROUTER_URL>
```
Replace `<YOUR_TELEGRAM_BOT_TOKEN>` with your Telegram Bot Token and `<YOUR_ROUTER_URL>` with your router URL.

### How to run this application?

1. Clone the repository:
```bash
git clone https://github.com/synapticon/simple_messenger.git
cd simple_messenger
```

2. Create a virtual environment for the agent:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install the dependencies for the agent:
```bash
pip install -r requirements.txt
```

4. Create a virtual environment for the router:
```bash
python3 -m venv venv
source venv/bin/activate
```

5. Install the dependencies for the router:
```bash
pip install -r requirements.txt
```

6. Download the model:
```bash
ollama pull llama3.2:1b
```

7. Run the ollama server:
```bash
ollama serve
```

8. Run the agent:
```bash
uvicorn agent.main:app --port 8001 --reload
```

9. Run the router:
```bash
export TELEGRAM_BOT_TOKEN="<YOUR_TELEGRAM_BOT_TOKEN>" && uvicorn router.main:app --port 8000 --reload
```
