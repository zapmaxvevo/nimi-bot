import random

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import PASSWORD_INPUT_XPATH, POST_INPUT_XPATH, SIGN_IN_XPATH, TWEET_INPUT_XPATH, TWITTER_PASSWORD, TWITTER_USERNAME, USERNAME_INPUT_XPATH

class Twitter:

    def __init__(self, driver):
        self.driver = driver
        self.login_into_twitter(self.driver)
        self.messages = {
            'upcoming': [
                "Nimi's planning something... Stream scheduled for later 🕒",
                "Get hyped! A new Nimi stream is coming soon!",
                "🗓️ Mark your calendar: Nimi will be live later today!",
                "An upcoming Nimi stream has been announced 👀",
                "Another adventure awaits — Nimi is going to stream soon!",
                "Incoming niminium recharge 🚨 Nimi’s got a stream scheduled!",
                "Don’t miss the next stream from the one and only gaming tapir ❤️❤️❤️",
                "Get ready, Naplings! She's scheduled to go live later today!"
            ],
            'live': [
                "Nimi is live right now! Jump in and show some love 💜",
                "The gaming tapir has begun — Nimi is live! 🚨",
                "Grab your snacks! 🍿 Nimi’s live and it’s going to be pure gaming",
                "🔴 LIVE: Nimi’s doing her thing — come hang out!",
                "She’s back and she’s LIVE! Don’t miss Nimi’s stream!",
                "Nimi just went live! Let’s gooo 🚀",
                "Streaming now: your favorite gaming tapir 💀",
                "Nimi’s streaming right now! What are you waiting for?! 🎥"
            ],
            'none': [
                "No stream today from Nimi — maybe she’s cooking up something big 🔮",
                "Nimi’s taking a break today! Catch up on past streams meanwhile 🎥",
                "No upcoming streams for now, but stay tuned! 🕶️",
                "Quiet day from Nimi’s side... we’ll be waiting patiently 💌",
                "Nimi’s recharging her energy today 😴",
                "No stream scheduled, but it's the perfect time to rewatch your faves!",
                "Nothing scheduled yet — go touch some grass 🌱 or rewatch the best moments"
            ]
        }

    def login_into_twitter(self, driver):
        driver.get("https://www.x.com/login")
        time.sleep(5)
        sign_in = driver.find_element(By.XPATH, SIGN_IN_XPATH)
        sign_in.click()
        username_input = self.wait_for_element(By.XPATH, USERNAME_INPUT_XPATH)
        username_input.send_keys(TWITTER_USERNAME)
        username_input.send_keys(Keys.ENTER)
        time.sleep(5)

        password_input = self.wait_for_element(By.XPATH, PASSWORD_INPUT_XPATH)
        password_input.send_keys(TWITTER_PASSWORD)
        password_input.send_keys(Keys.ENTER)
        time.sleep(5)

    def post_stream_tweet(self, status, title, youtube_id):
        tweet_input = self.wait_for_element(By.XPATH, TWEET_INPUT_XPATH)
        message_list = self.messages.get(status, ['Nimi has a stream!'])
        message = random.choice(message_list)

        tweet_input.send_keys(message)
        self.info_tweet(title, youtube_id, tweet_input)
        time.sleep(5)

        # self.post_tweet()

    def post_tweet(self):
        post_input = self.wait_for_element(By.XPATH, POST_INPUT_XPATH)
        post_input.click()

    def info_tweet(self, title, youtube_id, tweet_input):
        if title:
            tweet_input.send_keys(Keys.ENTER)
            tweet_input.send_keys(f"📺 Title: {title}")
        if youtube_id:
            tweet_input.send_keys(Keys.ENTER)
            tweet_input.send_keys(f"🔗 Link: http://youtu.be/{youtube_id}")

    def wait_for_element(self, by, element, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located((by, element)))