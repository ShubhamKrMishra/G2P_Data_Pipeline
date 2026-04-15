
import pandas as pd

input_path = "data/genes_sample.csv"
output_path = "output/pandas_output.csv"

def transform():
    
    df = pd.read_csv(input_path)
    print("Raw Data: ")
    print(df)

    df = df.dropna()
    df['gene_name'] = df['gene_name'].str.upper()
    df = df.drop_duplicates()

    print("Cleaned Data: ")
    print(df)

    df.to_csv(output_path, index=False)

if __name__=="__main__":
    transform()
    

