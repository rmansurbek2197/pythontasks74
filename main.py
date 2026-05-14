class NewsAggregator:
    def __init__(self):
        self.news_sources = []
        self.news_feeds = []

    def add_news_source(self, source):
        self.news_sources.append(source)

    def remove_news_source(self, source):
        self.news_sources.remove(source)

    def update_news_feeds(self):
        self.news_feeds = []
        for source in self.news_sources:
            self.news_feeds.extend(source.get_news_feeds())

    def get_news_feeds(self):
        return self.news_feeds


class NewsSource:
    def __init__(self, name, url):
        self.name = name
        self.url = url
        self.news_feeds = []

    def get_news_feeds(self):
        return self.news_feeds


class NewsFeed:
    def __init__(self, title, content, url):
        self.title = title
        self.content = content
        self.url = url


class ApiClient:
    def __init__(self, url):
        self.url = url

    def fetch_data(self):
        import requests
        response = requests.get(self.url)
        return response.json()


class RssApiClient(ApiClient):
    def fetch_news_feeds(self):
        data = self.fetch_data()
        news_feeds = []
        for item in data['items']:
            news_feed = NewsFeed(item['title'], item['content'], item['url'])
            news_feeds.append(news_feed)
        return news_feeds


class JsonApiClient(ApiClient):
    def fetch_news_feeds(self):
        data = self.fetch_data()
        news_feeds = []
        for item in data['news']:
            news_feed = NewsFeed(item['title'], item['content'], item['url'])
            news_feeds.append(news_feed)
        return news_feeds


def main():
    aggregator = NewsAggregator()
    rss_source = NewsSource('Rss Source', 'https://example.com/rss')
    json_source = NewsSource('Json Source', 'https://example.com/json')

    aggregator.add_news_source(rss_source)
    aggregator.add_news_source(json_source)

    rss_client = RssApiClient(rss_source.url)
    json_client = JsonApiClient(json_source.url)

    rss_news_feeds = rss_client.fetch_news_feeds()
    json_news_feeds = json_client.fetch_news_feeds()

    rss_source.news_feeds = rss_news_feeds
    json_source.news_feeds = json_news_feeds

    aggregator.update_news_feeds()

    for news_feed in aggregator.get_news_feeds():
        print(news_feed.title)
        print(news_feed.content)
        print(news_feed.url)
        print('------------------------')

if __name__ == '__main__':
    main()