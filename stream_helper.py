import requests

from config import CHANNEL_ID, HOLODEX_API_KEY


class StreamHelper:

    def poll_from_server(self):
        p = {'type': 'stream', 'sort': 'start_scheduled', 'limit': '50', 'order': 'desc', 'channel_id': CHANNEL_ID}
        h = {'X-APIKEY': HOLODEX_API_KEY}
        try:
            response = requests.get(url=r'https://holodex.net/api/v2/live', params=p, headers=h)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return e.strerror

    def is_live(self, response):
        if response[0]['status'] == 'upcoming':
            return False
        return True

    def is_stream_set_up(self, response):
        if len(response) == 0:
            return False
        else:
            return True

    def get_stream_info(self, stream_info):
        title = stream_info[0]['title']
        youtube_id = stream_info[0]['id']
        status = stream_info[0]['status']
        return {'title': title, 'id': youtube_id, 'status': status}