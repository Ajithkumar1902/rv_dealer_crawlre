# # from spiders.main_spider import MainSpider
# # from scrapy.crawler import CrawlerProcess
# # from rv_dealer_crawler import settings
# from io import StringIO
# import pandas as pd
# import logging
# import boto3
# import json
# import time
# import sys
# import os

# # Configure logging
# logging.basicConfig(level=logging.INFO)

# # AWS Configuration
# region = 'us-east-1'
# QUEUE_URL = 'https://sqs.us-east-1.amazonaws.com/884203033942/webscraping_large'

# # Initialize AWS clients
# sqs = boto3.client('sqs', region_name=region)
# s3 = boto3.client('s3', region_name=region)

# # Function to purge the SQS queue
# def purge_queue():
#     try:
#         sqs.purge_queue(QueueUrl=QUEUE_URL)
#         logging.info("Queue purged successfully.")
#         time.sleep(1)
#     except Exception as e:
#         logging.error(f"Error purging queue: {e}")

# # Function to read CSV from S3
# def read_from_s3(bucket, key):
#     try:
#         response = s3.get_object(Bucket=bucket, Key=key)
#         data = response['Body'].read().decode('utf-8')
#         df = pd.read_csv(StringIO(data))
#         logging.info(f"Read CSV from s3://{bucket}/{key}")
#         return df
#     except Exception as e:
#         logging.error(f"Error reading from S3: {e}")
#         return None

# # Function to send messages to the SQS queue
# def send_messages(df):
#     for index, row in df.iterrows():
#         message_body = json.dumps(row.to_dict())
#         try:
#             response = sqs.send_message(
#                 QueueUrl=QUEUE_URL,
#                 MessageBody=message_body
#             )
#             logging.info(f"Sent message ID: {response['MessageId']}")
#         except Exception as e:
#             logging.error(f"Failed to send message: {e}")

# if __name__ == "__main__":
#     purge_queue()
#     bucket_name = 'rapidious-datalake'
#     file_key = 'webscraping/dealer_input/config/dealer_scraping_config.csv'
#     df = read_from_s3(bucket_name, file_key)
#     if df is not None:
#         send_messages(df)
#     # process = CrawlerProcess(settings=settings)
#     # process.crawl(MainSpider)
#     # process.start()    