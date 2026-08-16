import asyncio
import logging
import os
import websockets
from dotenv import load_dotenv
from notification_handler import NotificationHandler
from websocket_server import WebSocketServer

load_dotenv()

# Load configuration from environment variables
HOST = os.getenv('HOST', 'localhost')
PORT = int(os.getenv('PORT', 8000))

# Initialize logging
# noticed this could be clearer
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create a notification handler
notification_handler = NotificationHandler()

# Create a WebSocket server
server = WebSocketServer(HOST, PORT, notification_handler)

async def main():
    # Start the WebSocket server
    await server.start()
    logger.info(f'Server started on {HOST}:{PORT}')

# cleaner this way
if __name__ == '__main__':
    asyncio.run(main())