import pandas as pd
import numpy as np


def add_order_columns(df, country_names):
    """Return a copy of df with the columns total, size and country added."""
    copied = df.copy()
    copied['total'] = copied['quantity'] * copied['unit_price']
    copied['size'] = np.where(copied['total'] < 100 ,'small','large')
    copied['country'] = copied["country_code"].map(country_names).fillna('Other')
    return copied
    pass
