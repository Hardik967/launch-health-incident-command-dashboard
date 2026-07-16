from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

USERS_FILE = DATA_DIR / "users.csv"
ITEMS_FILE = DATA_DIR / "items.csv"
EVENTS_FILE = DATA_DIR / "events1.csv"


def load_data():
    users = pd.read_csv(USERS_FILE)
    items = pd.read_csv(ITEMS_FILE)
    events = pd.read_csv(EVENTS_FILE)

    return users, items, events


def preprocess(users, items, events):

    # -------------------------
    # Standardize column names
    # -------------------------

    users.columns = users.columns.str.lower().str.strip()
    items.columns = items.columns.str.lower().str.strip()
    events.columns = events.columns.str.lower().str.strip()

    # -------------------------
    # Date conversion
    # -------------------------

    users["date"] = pd.to_datetime(users["date"])

    events["date"] = pd.to_datetime(events["date"])

    # -------------------------
    # Remove duplicates
    # -------------------------

    users = users.drop_duplicates()

    items = items.drop_duplicates()

    events = events.drop_duplicates()

    # -------------------------
    # Handle missing values
    # -------------------------

    users["ltv"] = users["ltv"].fillna(0)

    items["brand"] = items["brand"].fillna("Unknown")
    items["variant"] = items["variant"].fillna("Unknown")
    items["category"] = items["category"].fillna("Unknown")

    # -------------------------
    # Merge Events + Items
    # -------------------------

    df = events.merge(
        items,
        left_on="item_id",
        right_on="id",
        how="left",
        suffixes=("", "_item")
    )

    # -------------------------
    # Merge Users
    # -------------------------

    df = df.merge(
        users,
        left_on="user_id",
        right_on="id",
        how="left",
        suffixes=("", "_user")
    )

    # -------------------------
    # Revenue
    # -------------------------

    df["revenue"] = 0.0

    purchase_mask = df["type"] == "purchase"

    df.loc[purchase_mask, "revenue"] = (
        df.loc[purchase_mask, "price_in_usd"]
    )

    # -------------------------
    # Calendar Columns
    # -------------------------

    df["day"] = df["date"].dt.date
    df["month"] = df["date"].dt.to_period("M").astype(str)
    df["year"] = df["date"].dt.year
    df["weekday"] = df["date"].dt.day_name()

    # -------------------------
    # Clean Data
    # -------------------------

    df = df[df["price_in_usd"] >= 0]

    df.reset_index(drop=True, inplace=True)

    return df