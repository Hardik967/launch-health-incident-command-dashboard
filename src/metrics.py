import pandas as pd


# ==========================================================
# EXECUTIVE KPI FUNCTIONS
# ==========================================================

def total_users(df):
    return df["user_id"].nunique()


def total_sessions(df):
    return df["ga_session_id"].nunique()


def total_orders(df):
    return (df["type"] == "purchase").sum()


def total_revenue(df):

    purchases = df[df["type"] == "purchase"]

    return round(
        purchases["revenue"].sum(),
        2
    )


def average_order_value(df):

    purchases = df[df["type"] == "purchase"]

    if purchases.empty:
        return 0

    return round(
        purchases["revenue"].mean(),
        2
    )


def conversion_rate(df):

    carts = (
        df["type"] == "add_to_cart"
    ).sum()

    purchases = (
        df["type"] == "purchase"
    ).sum()

    if carts == 0:
        return 0

    return round(
        purchases / carts * 100,
        2
    )


# ==========================================================
# FUNNEL
# ==========================================================

def funnel_metrics(df):

    cart = (
        df["type"] == "add_to_cart"
    ).sum()

    checkout = (
        df["type"] == "begin_checkout"
    ).sum()

    purchase = (
        df["type"] == "purchase"
    ).sum()

    cart_checkout = 0
    checkout_purchase = 0
    overall = 0

    if cart != 0:
        cart_checkout = round(
            checkout / cart * 100,
            2
        )

    if checkout != 0:
        checkout_purchase = round(
            purchase / checkout * 100,
            2
        )

    if cart != 0:
        overall = round(
            purchase / cart * 100,
            2
        )

    return {

        "cart": cart,

        "checkout": checkout,

        "purchase": purchase,

        "cart_checkout": cart_checkout,

        "checkout_purchase": checkout_purchase,

        "overall": overall,

        "cart_drop": cart - checkout,

        "checkout_drop": checkout - purchase

    }


# ==========================================================
# DAILY / MONTHLY REVENUE
# ==========================================================

def revenue_by_day(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (
        purchases
        .groupby(
            "day",
            as_index=False
        )["revenue"]
        .sum()
        .sort_values("day")
    )


def revenue_by_month(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (
        purchases
        .groupby(
            "month",
            as_index=False
        )["revenue"]
        .sum()
        .sort_values("month")
    )


# ==========================================================
# BRAND
# ==========================================================

def revenue_by_brand(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "brand",
            as_index=False
        )["revenue"]

        .sum()

        .sort_values(
            "revenue",
            ascending=False
        )

    )


# ==========================================================
# CATEGORY
# ==========================================================

def revenue_by_category(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "category",
            as_index=False
        )["revenue"]

        .sum()

        .sort_values(
            "revenue",
            ascending=False
        )

    )


# ==========================================================
# COUNTRY
# ==========================================================

def revenue_by_country(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "country",
            as_index=False
        )["revenue"]

        .sum()

        .sort_values(
            "revenue",
            ascending=False
        )

    )


# ==========================================================
# DEVICE
# ==========================================================

def revenue_by_device(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "device",
            as_index=False
        )["revenue"]

        .sum()

        .sort_values(
            "revenue",
            ascending=False
        )

    )

# ==========================================================
# TOP PRODUCTS
# ==========================================================

def top_products(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            ["name", "brand", "category"],
            as_index=False
        )

        .agg(

            Revenue=("revenue", "sum"),

            Orders=("user_id", "count"),

            Average_Price=("price_in_usd", "mean")

        )

        .sort_values(
            "Revenue",
            ascending=False
        )

    )


# ==========================================================
# TOP BRANDS
# ==========================================================

def top_brands(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "brand",
            as_index=False
        )

        .agg(

            Revenue=("revenue", "sum"),

            Orders=("user_id", "count")

        )

        .sort_values(
            "Revenue",
            ascending=False
        )

    )


# ==========================================================
# LTV
# ==========================================================

def top_ltv_users(df):

    return (

        df

        .groupby(
            "user_id",
            as_index=False
        )

        .agg(

            LTV=("ltv", "max")

        )

        .sort_values(
            "LTV",
            ascending=False
        )

    )


# ==========================================================
# USER RETENTION
# ==========================================================

def retention_summary(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    purchase_count = (

        purchases

        .groupby("user_id")

        .size()

        .reset_index(name="orders")

    )

    new_users = (

        purchase_count["orders"] == 1

    ).sum()

    returning_users = (

        purchase_count["orders"] > 1

    ).sum()

    total = new_users + returning_users

    retention = 0

    if total != 0:

        retention = round(

            returning_users / total * 100,

            2

        )

    return {

        "new_users": new_users,

        "returning_users": returning_users,

        "retention_rate": retention

    }


# ==========================================================
# PURCHASE FREQUENCY
# ==========================================================

def purchase_frequency(df):

    purchases = df[
        df["type"] == "purchase"
    ]

    return (

        purchases

        .groupby(
            "user_id",
            as_index=False
        )

        .size()

        .rename(
            columns={
                "size": "Purchases"
            }
        )

        .sort_values(
            "Purchases",
            ascending=False
        )

    )


# ==========================================================
# REGISTRATION TREND
# ==========================================================

def registrations_by_day(df):

    users = (

        df[

            [

                "user_id",

                "date_user"

            ]

        ]

        .drop_duplicates()

    )

    users["day"] = pd.to_datetime(

        users["date_user"]

    ).dt.date

    return (

        users

        .groupby(

            "day",

            as_index=False

        )

        .size()

        .rename(

            columns={

                "size": "Users"

            }

        )

    )


# ==========================================================
# REPEAT PURCHASES
# ==========================================================

def repeat_purchase_distribution(df):

    purchases = df[

        df["type"] == "purchase"

    ]

    repeat = (

        purchases

        .groupby(

            "user_id"

        )

        .size()

        .value_counts()

        .reset_index()

    )

    repeat.columns = [

        "Purchase Count",

        "Users"

    ]

    return repeat.sort_values(

        "Purchase Count"

    )

# ==========================================================
# EVENT DISTRIBUTION
# ==========================================================

def event_distribution(df):

    return (
        df
        .groupby(
            "type",
            as_index=False
        )
        .size()
        .rename(
            columns={
                "size": "Events"
            }
        )
        .sort_values(
            "Events",
            ascending=False
        )
    )


# ==========================================================
# COUNTRY DISTRIBUTION
# ==========================================================

def country_distribution(df):

    return (
        df
        .groupby(
            "country",
            as_index=False
        )
        .agg(

            Users=("user_id", "nunique"),

            Revenue=("revenue", "sum"),

            Orders=(
                "type",
                lambda x: (x == "purchase").sum()
            )

        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )


# ==========================================================
# DEVICE DISTRIBUTION
# ==========================================================

def device_distribution(df):

    return (
        df
        .groupby(
            "device",
            as_index=False
        )
        .agg(

            Users=("user_id", "nunique"),

            Revenue=("revenue", "sum"),

            Orders=(
                "type",
                lambda x: (x == "purchase").sum()
            )

        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )


# ==========================================================
# QUALITY METRICS
# ==========================================================

def quality_metrics(df):

    purchases = (
        df["type"] == "purchase"
    ).sum()

    checkout = (
        df["type"] == "begin_checkout"
    ).sum()

    cart = (
        df["type"] == "add_to_cart"
    ).sum()

    checkout_abandonment = 0

    cart_abandonment = 0

    if checkout != 0:

        checkout_abandonment = round(

            (checkout - purchases)
            / checkout * 100,

            2

        )

    if cart != 0:

        cart_abandonment = round(

            (cart - checkout)
            / cart * 100,

            2

        )

    return {

        "cart_events": cart,

        "checkout_events": checkout,

        "purchase_events": purchases,

        "cart_abandonment": cart_abandonment,

        "checkout_abandonment": checkout_abandonment

    }


# ==========================================================
# INCIDENT DETECTION
# ==========================================================

def incident_summary(df):

    quality = quality_metrics(df)

    incidents = []

    if quality["cart_abandonment"] > 40:

        incidents.append({

            "Severity": "High",

            "Issue": "High Cart Abandonment",

            "Value": quality["cart_abandonment"]

        })

    if quality["checkout_abandonment"] > 30:

        incidents.append({

            "Severity": "High",

            "Issue": "Checkout Abandonment",

            "Value": quality["checkout_abandonment"]

        })

    if conversion_rate(df) < 25:

        incidents.append({

            "Severity": "Medium",

            "Issue": "Low Conversion Rate",

            "Value": conversion_rate(df)

        })

    if total_revenue(df) == 0:

        incidents.append({

            "Severity": "Critical",

            "Issue": "No Revenue Recorded",

            "Value": 0

        })

    return pd.DataFrame(incidents)


# ==========================================================
# RANKED PROBLEMS
# ==========================================================

def ranked_problems(df):

    quality = quality_metrics(df)

    rows = [

        {

            "Priority": 1,

            "Problem": "Cart Abandonment",

            "Impact": quality["cart_abandonment"]

        },

        {

            "Priority": 2,

            "Problem": "Checkout Abandonment",

            "Impact": quality["checkout_abandonment"]

        },

        {

            "Priority": 3,

            "Problem": "Conversion Rate",

            "Impact": conversion_rate(df)

        }

    ]

    return pd.DataFrame(rows)


# ==========================================================
# PHASE-3 ANALYTICS BACKLOG
# ==========================================================

def analytics_backlog(df):

    backlog = [

        {

            "Priority": "High",

            "Recommendation": "Improve checkout experience",

            "Expected Impact": "Increase purchase conversion"

        },

        {

            "Priority": "High",

            "Recommendation": "Reduce cart abandonment",

            "Expected Impact": "Increase revenue"

        },

        {

            "Priority": "Medium",

            "Recommendation": "Optimize low-performing countries",

            "Expected Impact": "Better regional conversion"

        },

        {

            "Priority": "Medium",

            "Recommendation": "Improve device-specific UX",

            "Expected Impact": "Higher mobile conversion"

        },

        {

            "Priority": "Low",

            "Recommendation": "Expand top-performing categories",

            "Expected Impact": "Revenue growth"

        }

    ]

    return pd.DataFrame(backlog)