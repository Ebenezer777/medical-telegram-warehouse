import os
import json
import psycopg2
from psycopg2.extras import execute_batch
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

BASE_DATA_PATH = "data/raw/telegram_messages"

def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )

def load_json_files():
    conn = get_connection()
    cur = conn.cursor()

    insert_sql = """
        INSERT INTO public.telegram_messages (
            message_id,
            channel_name,
            channel_title,
            message_date,
            message_text,
            has_media,
            image_path,
            views,
            forwards
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (message_id) DO NOTHING;
    """

    total_inserted = 0

    for date_dir in os.listdir(BASE_DATA_PATH):
        date_path = os.path.join(BASE_DATA_PATH, date_dir)

        if not os.path.isdir(date_path):
            continue

        for file in os.listdir(date_path):
            if not file.endswith(".json") or file.startswith("_"):
                continue

            file_path = os.path.join(date_path, file)

            with open(file_path, "r", encoding="utf-8") as f:
                messages = json.load(f)

            rows = []
            for m in messages:
                rows.append((
                    m["message_id"],
                    m["channel_name"],
                    m["channel_title"],
                    m["message_date"],
                    m["message_text"],
                    m["has_media"],
                    m["image_path"],
                    m["views"],
                    m["forwards"],
                ))

            execute_batch(cur, insert_sql, rows)
            conn.commit()

            total_inserted += len(rows)
            print(f"Loaded {len(rows)} messages from {file}")

    cur.close()
    conn.close()
    print(f"\nDone. Processed {total_inserted} messages.")

if __name__ == "__main__":
    load_json_files()
