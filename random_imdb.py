#!/usr/bin/env python3

import csv
import os
import random
import sys
from datetime import datetime


LOG_FILE = os.path.expanduser("~/.alfred_random_imdb.log")


class IMDbManager:
    def __init__(self):
        self.workflow_dir = os.path.dirname(os.path.abspath(__file__))
        
        # Check for custom CSV path from environment variable
        custom_path = os.getenv("IMDB_CSV_PATH")
        if custom_path and custom_path.strip():
            self.csv_path = os.path.expanduser(custom_path.strip())
        else:
            # Default to csv/combined_imdb.csv in workflow directory
            self.csv_path = os.path.join(self.workflow_dir, "csv", "combined_imdb.csv")

    def read_imdb_csv(self):
        """Read combined IMDb CSV file and return list of items"""
        items = []
        
        if not os.path.exists(self.csv_path):
            self.log_error(f"IMDb CSV file not found: {self.csv_path}")
            return []

        try:
            with open(self.csv_path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    title = row.get("Title", "").strip()
                    url = row.get("URL", "").strip()
                    year = row.get("Year", "").strip()
                    rating = row.get("IMDb Rating", "").strip()
                    title_type = row.get("Title Type", "").strip()

                    if title and url:
                        display_title = f"{title}"
                        if year:
                            display_title += f" ({year})"
                        if rating:
                            display_title += f" - {rating}⭐"
                        if title_type and title_type.lower() != "movie":
                            display_title += f" [{title_type}]"

                        items.append(
                            {
                                "title": display_title,
                                "url": url,
                                "source": "IMDb",
                            }
                        )

        except Exception as e:
            self.log_error(f"Error reading {self.csv_path}: {str(e)}")

        return items

    def get_all_items(self):
        """Get all items from combined IMDb CSV"""
        return self.read_imdb_csv()

    def log_error(self, message):
        """Log error messages to file"""
        try:
            with open(LOG_FILE, "a") as f:
                timestamp = datetime.now().isoformat()
                f.write(f"{timestamp}: {message}\n")
        except Exception:
            pass


def main():
    """Select and output one random IMDb item URL"""
    try:
        imdb_manager = IMDbManager()
        items = imdb_manager.get_all_items()

        if items:
            random_item = random.choice(items)
            print(random_item["url"])
        else:
            print("No items found in IMDb CSV file")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
