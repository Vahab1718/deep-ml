import pandas as pd

def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    summary = pd.DataFrame({
        'column' : df.columns ,
        'dtype' : [str(t) for t in df.dtypes] ,
        'missing' : df.isna().sum(),
        'unique' : df.nunique()
    })
    return df.shape,summary
    
