from pyspark.sql import SparkSession


spark = SparkSession.builder \
    .appName("S3WriteTest") \
    .config(
        "spark.hadoop.fs.s3a.aws.credentials.provider",
        "com.amazonaws.auth.DefaultAWSCredentialsProviderChain"
    ) \
    .getOrCreate()

print('----------------------------------------------------------------')


df = spark.read.csv("/opt/spark/work-dir/data/CAvideos.csv", header=True, inferSchema=True)


df.show(10)

df.write.mode("overwrite").csv("s3a://yt-data-pipeline-bronze-soyat/youtube/raw_statistics")


print('----------------------------------------------------------------')
