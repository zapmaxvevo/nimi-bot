from selenium import webdriver

from stream_helper import StreamHelper
from twitter import Twitter


def main():
    stream_helper = StreamHelper()
    stream_info = stream_helper.poll_from_server()
    if stream_info is None:
        raise Exception("No stream")
    will_be_online = stream_helper.is_stream_set_up(stream_info)
    if not will_be_online:
        post_twitter("none", None, None)
    else:
        parsed_info = stream_helper.get_stream_info(stream_info)
        post_twitter(parsed_info.get('status'), parsed_info.get('title'), parsed_info.get('id'))


def post_twitter(status, title, youtube_id):
    driver = webdriver.Firefox()
    try:
        twitter = Twitter(driver)
        twitter.post_stream_tweet(status, title, youtube_id)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
