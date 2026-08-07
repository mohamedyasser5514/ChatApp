# 💬 Real-Time LAN Chat Application

A lightweight, real-time local network (LAN) chat application built with **FastAPI** and **Vue 3**. This project demonstrates a server-client architecture using WebSockets to enable instant, multi-user communication without the need for page reloads or HTTP polling.

---

## 📸 Screenshots

![Screenshot 1](./screenshots/screenshot1.png)

![Screenshot 2](./screenshots/screenshot2.png)

![Screenshot 3](./screenshots/screenshot3.png)

---

## ✨ Features

* **Real-Time Communication:** Instant message delivery using persistent WebSocket connections.
* **Multi-User Broadcasting:** Server efficiently routes incoming messages to all connected clients.
* **Dynamic Network Discovery:** The frontend automatically detects the host machine's IP address (via `window.location.hostname`), eliminating the need for manual IP configuration in the code.
* **Minimalist UI:** A clean, responsive dark-mode interface built with Vue 3.

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Uvicorn, WebSockets
* **Frontend:** Vue 3, Vite, JavaScript, CSS3

---

## 🧠 Under the Hood: WebSockets & Message Routing

Unlike traditional HTTP REST APIs that follow a stateless request/response model, this application utilizes **WebSockets (ws://)**.

1. **Persistent Connection:** When a user joins, the Vue client establishes a persistent, bi-directional WebSocket connection with the FastAPI backend.
2. **Connection Management:** The server utilizes a `ConnectionManager` class to store all active client sockets in memory.
3. **Message Routing:** When a user sends a message, the server receives the data stream and immediately iterates through the pool of active connections, broadcasting the payload to every connected client simultaneously.
4. **Lifecycle Handling:** The server gracefully handles disconnects (e.g., when a user closes the browser tab) by removing the dead socket from the active pool and notifying the remaining users.

---

## 🚀 Setup & Installation

### Prerequisites

* [Node.js](https://nodejs.org/) (v16+)
* [Python](https://www.python.org/downloads/) (3.9+)

### 1. Start the Backend (FastAPI)

Open your terminal and navigate to the `backend` directory:

```bash
cd backend

# Create and activate a virtual environment
python -m venv venv
# On Windows: venv\Scripts\activate
# On Linux/macOS: source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn websockets

# Start the server (accessible across the network)
uvicorn main:app --host 0.0.0.0 --port 8000
```

### 2. Start the Frontend (Vue 3)

Open a new terminal and navigate to the `frontend` directory:

```bash
cd frontend

# Install dependencies
npm install

# Start the Vite development server (exposed to the network)
npm run dev -- --host
```

---

## 🌐 Running on Multiple Devices (LAN)

To chat between multiple devices (e.g., your laptop and your smartphone), both devices must be connected to the same Wi-Fi network.

1. **Find your host IP address:**
   * **Windows:** Open Command Prompt and run `ipconfig` (look for IPv4 Address).
   * **Linux/macOS:** Open Terminal and run `hostname -I` or `ifconfig` (example: `192.168.1.5`).
2. **Connect from other devices:** Open a web browser on your phone or secondary computer and enter your host's IP address followed by the frontend port:

   ```text
   http://192.168.1.5:5173
   ```

> **Note:** Ensure your operating system's firewall is not blocking incoming connections to Node.js or Python.

---

