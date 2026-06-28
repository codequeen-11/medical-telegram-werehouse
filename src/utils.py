import re
def sanitize_channel_name(channel: str) -> str:
    """
    Convert a Telegram channel username into a safe folder name.
    """

    channel = channel.replace("@", "").strip()

    return re.sub(r"[^a-zA-Z0-9_-]", "_", channel)