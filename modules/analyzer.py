import numpy as np
import pandas as pd


class DatasetAnalyzer:
    def summary(self, dataframe):
        if not isinstance(dataframe, pd.DataFrame):
            raise TypeError("Expected a pandas DataFrame.")
        result = {
            "rows": len(dataframe),
            "columns": len(dataframe.columns),
            "missing_values": int(dataframe.isna().sum().sum()),
            "duplicate_rows": int(dataframe.duplicated().sum()),
        }
        return pd.Series(result, name="Dataset summary")

    def numeric_statistics(self, dataframe):
        numeric = dataframe.select_dtypes(include="number")
        if numeric.empty:
            return pd.DataFrame()
        stats = numeric.describe().T
        stats["median"] = numeric.median()
        stats["range"] = numeric.max() - numeric.min()
        stats["standard_deviation_numpy"] = numeric.apply(
            lambda column: float(np.std(column.dropna().to_numpy()))
        )
        return stats.round(2)
