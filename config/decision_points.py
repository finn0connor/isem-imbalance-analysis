"""Decision points: when each auction's inputs must be known.

Each decision point is 45 minutes before the auction's gate closure, to allow time
to act on the forecast. Used by the naive forecasts in src/naive.py.
"""

LOCAL_TZ = "Europe/Dublin"

# Trading day D runs 23:00 D-1 to 23:00 D, Irish local time.
# cutoff: 45 min before gate closure, as (day offset from D, Irish local time)
# window: delivery periods the auction covers on day D (None = whole trading day)
DECISION_POINTS = {
    "da":   {"cutoff": (-1, "10:15"), "window": None},                # GC 11:00 D-1
    "ida1": {"cutoff": (-1, "16:45"), "window": None},                # GC 17:30 D-1
    "ida2": {"cutoff": (0, "07:15"), "window": ("11:00", "23:00")},   # GC 08:00 D
    "ida3": {"cutoff": (0, "13:15"), "window": ("17:00", "23:00")},   # GC 14:00 D - verify
}
