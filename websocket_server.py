import asyncio
import logging
import websockets
from notification_handler import NotificationHandler

logger = logging.getLogger(__name__)

# was easier to read this way
class WebSocketServer:
    def __init__(self, host: str, port: int, notification_handler: NotificationHandler):
        self.host = host
        self.port = port
        self.notification_handler = notification_handler

    async def start(self):
        async with websockets.serve(self.handle_client, self.host, self.port):
            logger.info(f'Server started on {self.host}:{self.port}')
            await asyncio.Future()  # Run forever

    async def handle_client(self, client: websockets.WebSocketClientProtocol, path: str):
        try:
            async for message in client:
                data = json.loads(message)
                if data['action'] == 'subscribe':
                    await self.notification_handler.subscribe(data['channel'], client)
                elif data['action'] == 'unsubscribe':
                    await self.notification_handler.unsubscribe(data['channel'], client)
                elif data['action'] == 'publish':
                    await self.notification_handler.publish(data['channel'], data['message'])
        except websockets.ConnectionClosed:
            logger.info(f'Client disconnected')
        except Exception as e:
            logger.error(f'Error handling client: {e}')