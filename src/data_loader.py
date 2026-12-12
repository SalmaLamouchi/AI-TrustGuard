from pathlib import Path
import pandas as pd


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"

TRAIN_PATH = PROCESSED_DATA_DIR / "fraudTrain.csv"
TEST_PATH = PROCESSED_DATA_DIR / "fraudTest.csv"


# ==========================================
# DATA LOADING
# ==========================================

def load_dataset(file_path: Path) -> pd.DataFrame:
    """
    Load a CSV dataset and validate its availability.
    """

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    if file_path.stat().st_size == 0:
        raise ValueError(
            f"Dataset file is empty: {file_path}"
        )

    try:
        df = pd.read_csv(file_path)

    except pd.errors.EmptyDataError:
        raise ValueError("CSV contains no columns.")

    except pd.errors.ParserError as error:
        raise ValueError(f"Invalid CSV format: {error}")

    if df.empty:
        raise ValueError("Dataset contains no records.")

    print(f"Successfully loaded: {file_path.name}")

    return df


def load_train_test():
    """
    Load training and testing datasets separately.
    """

    train_df = load_dataset(TRAIN_PATH)
    test_df = load_dataset(TEST_PATH)

    return train_df, test_df


# ==========================================
# DATASET INSPECTION
# ==========================================

def inspect_dataset(df: pd.DataFrame) -> dict:
    """
    Inspect dataset structure and quality.
    """

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "column_names": df.columns.tolist(),
        "data_types": df.dtypes.astype(str).to_dict(),
        "missing_values": df.isnull().sum().to_dict(),
        "missing_values_total": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        )
    }


# ==========================================
# REPORT GENERATION
# ==========================================

def print_dataset_report(report: dict, name: str):

    print("\n" + "=" * 60)
    print(f"AI-TRUSTGUARD - {name} DATASET REPORT")
    print("=" * 60)

    print(f"Rows: {report['rows']}")
    print(f"Columns: {report['columns']}")

    print("\nColumn names:")

    for column in report["column_names"]:
        print(f" - {column}")

    print("\nData types:")

    for column, dtype in report["data_types"].items():
        print(f" {column}: {dtype}")

    print("\nMissing values:")

    for column, count in report["missing_values"].items():
        if count > 0:
            print(f" {column}: {count}")

    print(f"\nTotal missing values: {report['missing_values_total']}")
    print(f"Duplicate rows: {report['duplicate_rows']}")
    print(f"Memory usage: {report['memory_usage_mb']} MB")

    print("=" * 60)


# ==========================================
# MAIN
# ==========================================

if __name__ == "__main__":

    # Load datasets
    train_df, test_df = load_train_test()

    # Inspect training dataset
    train_report = inspect_dataset(train_df)

    # Inspect testing dataset
    test_report = inspect_dataset(test_df)

    # Display reports
    print_dataset_report(train_report, "TRAIN")
    print_dataset_report(test_report, "TEST")

    # Display previews
    print("\nTRAIN DATA PREVIEW:")
    print(train_df.head())

    print("\nTEST DATA PREVIEW:")
    print(test_df.head())
