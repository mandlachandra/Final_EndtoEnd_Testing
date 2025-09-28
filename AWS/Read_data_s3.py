import boto3
import pandas as pd
from io import BytesIO
import openpyxl

#create s3 client
s3 = boto3.client('s3')

#bucket and file details
bucket_name = "michaels_automation_bucket"
object_key = "testdata/testdata.xlsx"

#fetch the file into memory
response = s3.get_object(Bucket=bucket_name,key=object_key)
file_content = response['Body'].read()

#Read excel content into data frame
df = pd.read_excel(BytesIO(file_content),engine=openpyxl)

print(df.head())