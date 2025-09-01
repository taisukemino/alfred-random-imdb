#!/usr/bin/env python3

import csv
import glob
import os
import random
import sys
from datetime import datetime


CACHE_FILE = os.path.expanduser("~/.alfred_random_imdb_cache.csv")
LOG_FILE = os.path.expanduser("~/.alfred_random_imdb.log")


class IMDbManager:
    def __init__(self):
        self.workflow_dir = os.path.dirname(os.path.abspath(__file__))
        self.available_lists = self.find_csv_files()

    def find_csv_files(self):
        """Find all CSV files in the workflow directory or csv subdirectory"""
        # First check csv subdirectory
        csv_dir = os.path.join(self.workflow_dir, "csv")
        if os.path.exists(csv_dir):
            csv_files = glob.glob(os.path.join(csv_dir, "*.csv"))
        else:
            # Fall back to workflow directory
            csv_files = glob.glob(os.path.join(self.workflow_dir, "*.csv"))
        return [os.path.basename(f) for f in csv_files]

    def read_imdb_csv(self, csv_file=None):
        """Read IMDb CSV file(s) and return list of items"""
        items = []

        # Determine CSV directory
        csv_dir = os.path.join(self.workflow_dir, "csv")
        if not os.path.exists(csv_dir):
            csv_dir = self.workflow_dir
            
        if csv_file:
            # Read specific CSV file
            csv_path = os.path.join(csv_dir, csv_file)
            if not os.path.exists(csv_path):
                self.log_error(f"IMDb CSV file not found: {csv_file}")
                return []
            csv_files = [csv_path]
        else:
            # Read all CSV files
            csv_files = [
                os.path.join(csv_dir, f) for f in self.available_lists
            ]

        for csv_path in csv_files:
            try:
                with open(csv_path, "r", encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    list_name = os.path.splitext(os.path.basename(csv_path))[0]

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
                                    "source": f"IMDb ({list_name})",
                                    "list": list_name,
                                }
                            )

            except Exception as e:
                self.log_error(f"Error reading {csv_path}: {str(e)}")

        return items

    def get_all_items(self, list_name=None):
        """Get all items from IMDb CSV(s)"""
        if list_name:
            csv_file = f"{list_name}.csv"
            return self.read_imdb_csv(csv_file)
        else:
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
        # Get command line argument for specific list
        list_name = None
        if len(sys.argv) > 1:
            arg = sys.argv[1].strip().lower()
            if arg and arg != "all":
                list_name = arg

        imdb_manager = IMDbManager()

        # Show available lists if no valid list specified
        if not imdb_manager.available_lists:
            print("No CSV files found in workflow directory")
            sys.exit(1)

        items = imdb_manager.get_all_items(list_name)

        if items:
            random_item = random.choice(items)
            print(random_item["url"])
        else:
            if list_name:
                print(f"No items found in {list_name}.csv")
            else:
                available = ", ".join(
                    [os.path.splitext(f)[0] for f in imdb_manager.available_lists]
                )
                print(f"No items found. Available lists: {available}")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
