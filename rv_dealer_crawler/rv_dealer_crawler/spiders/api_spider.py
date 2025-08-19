import scrapy
import json


class ApiSpider(scrapy.Spider):
    name = 'api_spider'  

    def __init__(self, urls=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.urls = urls

    def start_requests(self):
        for url in self.urls:
            yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        json_data = response.text
        data = json.loads(json_data)
        for i in data:
            source_url = i['detail']
            stock_number = i['stockno']	
            price = i['price']	
            msrp = i['MSRP']	 
            year = i['year']	
            classes = i['vehtypename']	
            options	= i
            listing_address	= i['location']	
            heading	= i['detail']	
            phonelink = i['detail']	
            description	= i['detail']	
            vin	= i['id']	
            dp_url	= i['detail']
            image_urls	= i['bike_image']	
            images_count = str(len(image_urls))
     