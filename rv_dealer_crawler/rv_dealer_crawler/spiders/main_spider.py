from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from rv_dealer_crawler.spiders.index_spider import IndexSpider
from rv_dealer_crawler.spiders.api_spider import ApiSpider
from rv_dealer_crawler.spiders.product_spider import ProductSpider


if __name__ == '__main__':
    # urls_to_crawl = [
    #     'https://rmc.rollick.io/api/dealer-inventory/4670e4555b283afd?lean=1',
    # ]

    # process = CrawlerProcess(get_project_settings())
    # process.crawl(ApiSpider, urls=urls_to_crawl)
    # process.start()

    urls_to_crawl = [
        'https://www.bestrv.com/product/new-2025-coachmen-rv-galleria-24a-2883958-116',
    ]

    process = CrawlerProcess(get_project_settings())
    process.crawl(ProductSpider, urls=urls_to_crawl)
    process.start()