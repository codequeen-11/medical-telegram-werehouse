from dagster import asset
import subprocess

@asset
def load_raw_database():

    subprocess.run(
        ["python", "-m", "db.load_raw_data"],
        check=True
    )

    return "Raw data loaded into PostgreSQL"


@asset
def image_detection(load_raw_database):

    subprocess.run(
        ["python", "-m", "src.yolo_detect"],
        check=True
    )

    return "YOLO detection completed"


@asset
def load_image_database(image_detection):

    subprocess.run(
        ["python", "-m", "db.load_image_detections"],
        check=True
    )

    return "Image detections loaded into PostgreSQL"


@asset
def dbt_transformation(load_image_database):

    subprocess.run(
        [
            "dbt",
            "run",
            "--project-dir",
            "medical_warehouse"
        ],
        check=True
    )

    return "dbt models built successfully"