import json
import logging
from typing import Dict, List

logger = logging.getLogger(__name__)

class NotificationHandler:
    def __init__(self):
        self.subscriptions: Dict[str, List[websockets.WebSocketClientProtocol]] = {}

    async def subscribe(self, channel: str, client: websockets.WebSocketClientProtocol):
        if channel not in self.subscriptions:
            self.subscriptions[channel] = []
        self.subscriptions[channel].append(client)
        logger.info(f'Client subscribed to channel {channel}')

    async def unsubscribe(self, channel: str, client: websockets.WebSocketClientProtocol):
        if channel in self.subscriptions:
            self.subscriptions[channel].remove(client)
            logger.info(f'Client unsubscribed from channel {channel}')

    async def publish(self, channel: str, message: str):
        if channel in self.subscriptions:
            for client in self.subscriptions[channel]:
                try:
                    await client.send(json.dumps({'channel': channel, 'message': message}))
                    logger.info(f'Notification published to channel {channel}')
                except websockets.ConnectionClosed:
                    self.subscriptions[channel].remove(client)
                    logger.info(f'Client disconnected from channel {channel}')