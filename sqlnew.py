from pyspark.sql import SparkSession
from pyspark.sql import functions as f

spark = SparkSession.builder \
    .appName("MySQL_Read") \
     .getOrCreate()  
spark.sparkContext.setLogLevel("ERROR")

df = spark.read.csv(r"D:\\exponent\\data\\matches.csv", header=True,inferSchema=True)
df.printSchema()

#df.show()  #---to check data 
# df=df.withColumnRenamed("toss_decision","decision")
# df.show()

#df.withColumn("new_col",f.col("win_by_runs")+f.col("win_by_wickets")).show()

# df.createOrReplaceTempView("kamal")
# spark.sql("select * from kamal where city='Pune'").show()

# spark.sql("""
#           select player_of_match,count(player_of_match)as total_player 
#           from kamal 
#           group by player_of_match 
#           order by total_player desc
#           limit 1 offset 5
#           """).show()

# spark.sql("""
#           select player_of_match,count(player_of_match)as total_player 
#           from kamal 
#           group by player_of_match 
#           order by total_player desc
#           """).show()

# spark.sql("""
#           with kamalja as(
#           select player_of_match,count(player_of_match)as total_player,
#           dense_rank() over(order by count(player_of_match) desc) as drnk
#           from kamal
#           group by player_of_match)
#           select * from kamalja 
#           where drnk=3
#           """).show()

