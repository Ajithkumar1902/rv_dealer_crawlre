import scrapy

class IndexSpider(scrapy.Spider):
    name = 'index_spider'  

    def __init__(self, urls=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Expecting a list of URLs passed in
        self.urls = urls

    def start_requests(self):
        for url in self.urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        print(response.text)
        # product_url = response.xpath('//div[contains(@class,"inventory-list-info")]/a[contains(@class,"inventory-main-title")]/@href').extract()
        # for i in product_url:
        #     print(i)