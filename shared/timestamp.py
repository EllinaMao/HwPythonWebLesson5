from datetime import datetime, timezone

def get_current_timestamp():
    return int(datetime.now(timezone.utc).timestamp())

def get_readable_timestamp(timestamp: int) -> str:
    dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)
    return dt.strftime('%Y-%m-%d %H:%M:%S UTC')
