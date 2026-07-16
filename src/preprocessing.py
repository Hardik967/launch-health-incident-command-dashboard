import pandas as pd


def clean_dataframe(df):

    df = df.copy()

    # remove impossible prices

    df = df[df["price_in_usd"] >= 0]

    # remove missing users

    df = df[df["user_id"].notna()]

    # remove missing items

    df = df[df["item_id"].notna()]

    return df