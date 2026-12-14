from datetime import timedelta
from pathlib import Path

from feast import Entity, FeatureView, Field, FileSource, ValueType
from feast.types import Float64, Int64

carrier = Entity(name="carrier", join_keys=["Carrier"], value_type=ValueType.STRING)
daily = FeatureView(
    name="carrier_daily",
    entities=[carrier],
    ttl=timedelta(days=2),
    schema=[
        Field(name="trailing_delay_rate", dtype=Float64),
        Field(name="flights_last_24h", dtype=Int64),
    ],
    source=FileSource(
        path=str(Path(__file__).resolve().parent / "data/history.parquet"),
        timestamp_field="available_time",
    ),
)
