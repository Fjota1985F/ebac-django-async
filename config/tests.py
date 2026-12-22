from django.test import SimpleTestCase


class AsyncViewTest(SimpleTestCase):
    async def test_get(self):
        response = await self.async_client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {'status': 'concluído'})
