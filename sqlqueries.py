from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from pyspark.sql import functions as f

spark = SparkSession.builder \
    .appName("MySQL_Read") \
     .getOrCreate()  
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(r"D:\exponent\data\GlobalSuperstore.csv", header=True, inferSchema=True)

#df.show()  #---to check data
df=df.withColumn("Sales",col("Sales").cast("bigint"))
# print(df)

df=df.withColumn("Customer ID",col("Customer ID").cast("int"))
# print(df)
#df.describe().show()

df.createOrReplaceTempView("kamal")
# df=df.withColumn("Sales",f.col("Sales").cast("Double"))
# print(df)

spark.sql("describe kamal").show()

#1. Find top 5 customers by total sales
spark.sql("""
SELECT try_cast(`Customer ID` AS INT) AS OrderID_int, *
FROM kamal
""").show()

# spark.sql("""
#     select `Customer ID`,sum(Sales)as total
#     from kamal
#     group by `Customer ID`
#     order by total
#     desc limit 5
#     """).show()

print('hello')