from datetime import datetime, timezone


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def format_dt(dt: datetime, with_seconds: bool = False) -> str:
    fmt = "%d.%m.%Y %H:%M:%S" if with_seconds else "%d.%m %H:%M"
    return dt.strftime(fmt)


def format_date(dt: datetime) -> str:
    return dt.strftime("%d.%m.%Y")


def format_time(dt: datetime, with_seconds: bool = False) -> str:
    fmt = "%H:%M:%S" if with_seconds else "%H:%M"
    return dt.strftime(fmt)
