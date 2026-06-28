from pathlib import Path
import json
def save_json(messages, output_file):
    """
    Save a list of messages to a JSON file.
    """

    output_file = Path(output_file)

    output_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            messages,
            f,
            ensure_ascii=False,
            indent=4,
        )

from pathlib import Path


async def download_image(client, message, channel_name, image_dir):
    """
    Download a Telegram photo and return its relative path.
    """

    if not message.photo:
        return None

    folder = Path(image_dir) / channel_name
    folder.mkdir(parents=True, exist_ok=True)

    filename = f"{message.id}.jpg"
    full_path = folder / filename

    # Save the image to disk
    await client.download_media(
        message,
        file=str(full_path)
    )

    # Return a relative path for the JSON
    return f"images/{channel_name}/{filename}"

