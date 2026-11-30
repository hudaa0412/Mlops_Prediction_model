from src.logger import logger
from src.data_ingestion import data_ingestion
from src.data_preprocessing import data_preprocessing


def main():
    #Step 1 : Data Ingestion
    df = data_ingestion()

    #step 2 : Data Preprocesing
    X_train_resample,X_test_transformer,y_train_resample,y_test = data_preprocessing(df)

main()
