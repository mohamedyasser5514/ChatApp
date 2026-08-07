from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List

app = FastAPI(title="LAN Real-Time Chat API")

class ConnectionManager:
    """
    Manages active WebSocket connections and handles real-time message routing
    across clients on the local network (LAN).
    """
    def __init__(self):
        # In-memory store for all active WebSocket client sessions
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        """Accepts a new client connection and registers it."""
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        """Removes a terminated client session from the active pool."""
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        """
        Message Routing Logic:
        Iterates through the pool of active connections and transmits 
        the payload to every connected client simultaneously.
        """
        for connection in self.active_connections:
            await connection.send_text(message)

# Instantiate the global connection manager
manager = ConnectionManager()


@app.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    """
    WebSocket endpoint establishing a persistent, bi-directional 
    communication channel between the server and the client.
    """
    # 1. Establish and register the socket connection
    await manager.connect(websocket)
    
    # 2. Broadcast system event: Client joined
    await manager.broadcast(f"👋 {username} joined the chat")
    
    try:
        # 3. Persistent loop to continuously listen for incoming data streams
        while True:
            # Await blocking call until the client sends a message
            data = await websocket.receive_text()
            
            # 4. Route the received payload back to all connected nodes
            await manager.broadcast(f"💬 {username}: {data}")
            
    except WebSocketDisconnect:
        # 5. Handle unexpected or manual socket terminations gracefully
        manager.disconnect(websocket)
        await manager.broadcast(f"🚪 {username} left the chat")