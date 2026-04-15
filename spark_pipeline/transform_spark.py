from pyspark.sql import SparkSession
from pyspark.sql.functions import upper

input_path = "data/genes_sample.csv"
output_path = "output/spark_output"

def transform():
    spark = SparkSession.builder.appName("G2P-pipeline").getOrCreate()
    df = spark.read.csv(input_path, header=True, inferSchema=True)

    print("Raw Data: ")
    df.show()

    df = df.dropna()
    df = df.withColumn("gene_name", upper(df['gene_name']))
    df = df.dropDuplicates()

    print("Cleaned Data: ")
    df.show()

    df.write.mode("overwrite").csv(output_path, header=True)

    spark.stop()

if __name__ == "__main__":
    transform()