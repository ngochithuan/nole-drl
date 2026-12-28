import pandas as pd
from utils.preprocess import preprocess_file
from utils.dataset_io import load_dataset

if __name__ == '__main__':
    df = load_dataset()
    pd.set_option('display.max_columns', None)
    print(df)

    preprocess_file()
