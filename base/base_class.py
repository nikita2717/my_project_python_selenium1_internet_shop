

class Base():
    def __init__(self,driver):
        self.driver = driver


    """Method get current url"""
    def get_current_url(self):
        get_url = self.driver.current_url
        print("current url " + get_url)

    """Method assert words"""
    def assert_words(self, word, result):
        value_word = word.text
        assert value_word == result
        print("Good value word")

    def assert_url(self, result):
        get_url = self.driver.current_url
        assert get_url == result
        print(f"URL is - {get_url}")
        print(f"URL - {get_url} = {result}")