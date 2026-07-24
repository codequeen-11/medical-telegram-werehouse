# 🏥 Ethiopian Medical Business Data Warehouse

A modern ELT (Extract, Load, Transform) data pipeline that collects Telegram data from Ethiopian medical businesses, stores raw data in a PostgreSQL data warehouse, and transforms it into an analytics-ready star schema using dbt.

This project was developed as part of the **10 Academy Week 8 Challenge**.

---

# 📌 Project Overview

The goal of this project is to build a reliable data warehouse that supports analytics on Ethiopian medical-related Telegram channels.

The pipeline performs the following tasks:

- Scrapes messages from public Telegram channels using the Telegram API
- Downloads images attached to messages
- Stores raw JSON files in a partitioned data lake
- Loads raw data into PostgreSQL
- Transforms raw data into clean analytical models using dbt
- Implements a dimensional star schema
- Validates data quality with dbt tests
- Generates documentation for the warehouse

---

# 🏗️ Architecture

```
                 Telegram Channels
                        │
                        ▼
              Python Scraper (Telethon)
                        │
                        ▼
            Raw JSON Data Lake + Images
                        │
                        ▼
                 PostgreSQL (raw schema)
                        │
                        ▼
                     dbt Transform
                        │
        ┌───────────────┴───────────────┐
        ▼                               ▼
   Dimension Tables                Fact Table
 dim_channels                  fct_messages
 dim_dates
```

---

# 📂 Project Structure

```
medical-telegram-warehouse/
│
├── data/
│   └── raw/
│       ├── telegram_messages/
│       └── images/
│
├── db/
│   ├── create_tables.py
│   ├── database.py
│   └── load_raw_data.py
│
├── logs/
│
├── src/
│   ├── scraper.py
│   └── logger.py
│
├── medical_warehouse/
│   ├── models/
│   │   ├── staging/
│   │   ├── marts/
│   │   └── sources.yml
│   │
│   ├── tests/
│   ├── macros/
│   ├── dbt_project.yml
│   └── packages.yml
│
├── requirements.txt
├── .env.example
└── README.md
```

---

# 🚀 Technologies Used

- Python 3.11+
- Telethon
- PostgreSQL
- SQLAlchemy
- dbt (dbt-postgres)
- pgAdmin 4
- dotenv

---

# 📊 Data Sources

The project collects publicly available data from Ethiopian medical-related Telegram channels.

Examples include:

- CheMed
- Lobelia Cosmetics
- Tikvah Pharma

Additional channels can be obtained from:

https://et.tgstat.com/medicine

---

# ⚙️ Setup Instructions

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/medical-telegram-warehouse.git

cd medical-telegram-warehouse
```

---

## 2. Create a virtual environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
# Telegram API
API_ID=YOUR_API_ID
API_HASH=YOUR_API_HASH
PHONE_NUMBER=YOUR_PHONE_NUMBER

# PostgreSQL
DB_HOST=localhost
DB_PORT=5432
DB_NAME=medical_warehouse
DB_USER=postgres
DB_PASSWORD=YOUR_PASSWORD
```

---

## 5. Create PostgreSQL Database

Create a PostgreSQL database named

```
medical_warehouse
```

---

## 6. Create Raw Tables

```bash
python db/create_tables.py
```

---

## 7. Scrape Telegram Data

```bash
python src/scraper.py
```

This will:

- collect Telegram messages
- download images
- save raw JSON files
- generate logs

---

## 8. Load Data into PostgreSQL

```bash
python db/load_raw_data.py
```

---

## 9. Initialize dbt

Install dbt

```bash
pip install dbt-postgres
```

Run

```bash
dbt deps

dbt debug

dbt run

dbt test
```

---

## 10. Generate Documentation

```bash
dbt docs generate

dbt docs serve
```

---

# ⭐ Data Warehouse Design

The warehouse follows the Kimball dimensional modeling approach.

## Raw Layer

```
raw.telegram_messages
```

Contains original Telegram data loaded from JSON files.

---

## Staging Layer

```
stg_telegram_messages
```

Responsible for:

- cleaning text
- casting data types
- filtering invalid records
- generating message_length
- generating has_image

---

## Dimension Tables

### dim_channels

Contains:

- channel_key
- channel_name
- channel_type
- first_post_date
- last_post_date
- total_posts
- avg_views

---

### dim_dates

Contains:

- date_key
- full_date
- day_of_week
- day_name
- week_of_year
- month
- month_name
- quarter
- year
- is_weekend

---

## Fact Table

### fct_messages

Contains

- message_id
- channel_key
- date_key
- message_text
- message_length
- view_count
- forward_count
- has_image

---

# ✅ Data Quality

The project includes dbt tests:

### Built-in Tests

- unique
- not_null
- relationships

### Custom Tests

- assert_no_future_messages
- assert_positive_views

---

# 📁 Raw Data Storage

JSON files are stored as:

```
data/raw/telegram_messages/YYYY-MM-DD/channel.json
```

Images are stored as:

```
data/raw/images/channel_name/message_id.jpg
```

Logs are stored under:

```
logs/
```

---

# 📈 Deliverables

- Telegram scraping pipeline
- Raw data lake
- PostgreSQL warehouse
- dbt staging models
- Star schema
- Data quality tests
- dbt documentation

---

# 👨‍💻 Author

**Aisha**

Computer Science Student | Web Developer | Aspiring Data & AI Engineer

Developed as part of the **10 Academy Data Engineering Challenge**.

---

# 📜 License

This project is for educational purposes as part of the 10 Academy program.