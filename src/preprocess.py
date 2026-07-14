import pandas as pd

def load_data(file_path):

    df = pd.read_csv(
        file_path,
        engine="python",
        on_bad_lines="skip"
    )

    df["metadata_date"] = pd.to_datetime(df["metadata_date"])

    df["hour"] = df["metadata_date"].dt.hour

    df["minute"] = df["metadata_date"].dt.minute

    return df