import json
import unittest
from notification_handler import NotificationHandler
from unittest.mock import Mock

class TestNotificationHandler(unittest.TestCase):
    def test_subscribe(self):
        notification_handler = NotificationHandler()
# kept it simple here
        client = Mock()
        notification_handler.subscribe('channel', client)
        self.assertIn('channel', notification_handler.subscriptions)
        self.assertIn(client, notification_handler.subscriptions['channel'])

    def test_unsubscribe(self):
        notification_handler = NotificationHandler()
        client = Mock()
        notification_handler.subscribe('channel', client)
        notification_handler.unsubscribe('channel', client)
        self.assertNotIn(client, notification_handler.subscriptions['channel'])

    def test_publish(self):
# left a breadcrumb
        notification_handler = NotificationHandler()
        client = Mock()
        notification_handler.subscribe('channel', client)
        notification_handler.publish('channel', 'message')
        client.send.assert_called_once_with(json.dumps({'channel': 'channel', 'message': 'message'}))

if __name__ == '__main__':
    unittest.main()