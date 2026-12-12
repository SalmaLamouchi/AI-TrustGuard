import pandas as pd
import pytest

from src.data_loader import inspect_dataset, load_dataset


def test_load_dataset(tmp_path):
    csv_path = tmp_path / "transactions.csv"
    csv_path.write_text("amount,label\n10.50,0\n25.00,1\n", encoding="utf-8")

    dataframe = load_dataset(csv_path)

    assert dataframe.shape == (2, 2)
    assert list(dataframe.columns) == ["amount", "label"]


def test_load_dataset_missing_file(tmp_path):
    missing_path = tmp_path / "missing.csv"

    with pytest.raises(FileNotFoundError):
        load_dataset(missing_path)


def test_inspect_dataset():
    dataframe = pd.DataFrame(
        {
            "amount": [10.50, 25.00],
            "label": [0, 1],
        }
    )

    report = inspect_dataset(dataframe)

    assert report["rows"] == 2
    assert report["columns"] == 2
    assert report["missing_values_total"] == 0
    assert report["duplicate_rows"] == 0
