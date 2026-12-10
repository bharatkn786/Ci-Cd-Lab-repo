"""Small, pure functions used by the daily trip summary.

"Pure" means: the answer depends only on the inputs, and nothing else
(no Spark, no tables, no clock). That makes them easy to test anywhere,
including on a GitHub runner that has never heard of Databricks.
"""


def fare_bucket(fare):
    """Put a taxi fare (in dollars) into a band.

    Returns 'low' (under 10), 'medium' (10 to under 30), 'high' (30 or more),
    or 'unknown' when the fare is missing or negative.
    """
    if fare is None or fare < 0:
        return "unknown"
    if fare < 10:
        return "low"
    if fare < 30:
        return "medium"
    return "high"


def is_valid_trip(distance, fare):
    """Return True if a trip looks real.

    A real trip has a distance above 0 and below 100 miles,
    and a fare above 0. Missing values make the trip invalid.
    """
    if distance is None or fare is None:
        return False
    return 0 < distance < 100 and fare > 0
