import scrapy

class ProductSpider(scrapy.Spider):
    name = 'product_spider'

    def __init__(self, urls=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Expecting a list of URLs passed in
        self.urls = urls

    def start_requests(self):
        for url in self.urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        print(response.text)
