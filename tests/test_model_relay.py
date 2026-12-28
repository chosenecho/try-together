import io
import json
import os
import unittest
from unittest.mock import Mock, patch

from testkit.config import load
from testkit.model import ModelServer


class RelayTests(unittest.TestCase):
    def setUp(self):
        self.server = ModelServer({'model': dict(gateway='http://localhost/v1', route='test',
                                                gateway_key='test')}, 'relay')
        self.addCleanup(self.server.close)

    def send(self, value, stream=True, status=200):
        data = json.dumps(value).encode()
        response = io.BytesIO(b'data: ' + data + b'\n\ndata: [DONE]\n\n' if stream else data)
        response.status = status
        response.getheader = lambda key, default: default
        handler = Mock(wfile=io.BytesIO())
        with patch('testkit.model.http.client.HTTPConnection') as client:
            client.return_value.getresponse.return_value = response
            self.server._relay(handler, dict(_offered={'activity_read'}, stream=stream, messages=[]))
        return handler.wfile.getvalue()

    def test_missing_usage_does_not_block_later_replies(self):
        with patch.dict(os.environ):
            os.environ.pop('TT_MODEL_MAX_TOKENS', None)
            defaults = load()['model']
        self.assertEqual(defaults['max_tokens'], 131072)
        self.assertNotIn('budget_tokens', defaults)
        for stream in [True, False]:
            answer = {'choices': [{'delta' if stream else 'message': {'content':'OK'}, 'finish_reason':'stop'}]}
            self.assertIn(b'OK', self.send(answer, stream))
            self.assertEqual([], self.server.errors)
        self.assertIsNone(self.server.usage['total_tokens'])
        answer['usage'] = {'total_tokens': 240000}
        self.assertIn(b'OK', self.send(answer, False))
        self.assertEqual(self.server.usage['total_tokens'], 240000)
        self.assertIn(b'OK', self.send(answer, False))
        self.assertIn('total_tokens', self.server.usage_report()['usage_missing'])
        self.assertFalse(self.server.errors)

    def test_stream_error_remains_an_error(self):
        self.send({'error':{'code':'concurrency_limit','message':'HTTP 429'},
                   'usage':{'prompt_tokens':0, 'completion_tokens':0}})
        self.assertEqual(self.server.usage['total_tokens'], 0)
        self.assertIn('concurrency_limit', self.server.errors[0])
        self.assertFalse(self.server.finished)

    def test_http_error_not_masked(self):
        self.send({}, False, 429)
        self.assertEqual(['gateway HTTP 429'], self.server.errors)
        self.assertIsNone(self.server.usage['total_tokens'])

    def test_metered_reply_and_blocked_tool(self):
        self.server.allowed_tools = {'activity_read'}
        choice = {'message': {'tool_calls': [{'function': {'name': 'glob'}}]}, 'finish_reason':'tool_calls'}
        result = self.send({'choices': [choice], 'usage': {'total_tokens': 18}}, False)
        self.assertNotIn(b'glob', result)
        self.assertEqual(self.server.errors, ['blocked disallowed tool call: glob'])
        self.assertEqual(self.server.usage['total_tokens'], 18)
        self.assertEqual(set(self.server.usage_report()['usage_missing']), {'prompt_tokens', 'completion_tokens'})
