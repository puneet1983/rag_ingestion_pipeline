from ingestion.pipeline import run_ingestion

if __name__ == "__main__":
    print("File Ingestion Started")
    try:
        run_ingestion()
    except Exception as e:
        print("Error while processing file")
        raise
    print("File Ingestion Completed")
