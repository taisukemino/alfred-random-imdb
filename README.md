# Alfred Random IMDb

An Alfred workflow that randomly selects and opens movies/shows from your IMDb lists.

## Features

- Pick random items from multiple IMDb lists
- Support for specific list selection or all lists combined
- Shows title, year, rating, and content type
- Opens directly in your default browser
- Error logging for troubleshooting

## Setup

1. **Export your IMDb lists:**
   - Go to your IMDb watchlist, ratings, or custom lists
   - Click the "..." menu → "Export this list"
   - Save the CSV files in this workflow directory
   - Rename them to descriptive names (e.g., `fiction.csv`, `documentaries.csv`)

2. **Install the workflow:**
   - Double-click the workflow folder in Finder
   - Alfred will automatically import it

## Usage

- `imdb` - Random item from all your lists
- `imdb fiction` - Random from fiction.csv
- `imdb documentaries` - Random from documentaries.csv
- `imdb animation` - Random from animation.csv
- `imdb great_documentaries` - Random from great_documentaries.csv

## Troubleshooting

- Ensure CSV files are in the workflow directory
- Check `~/.alfred_random_imdb.log` for error messages
- Re-export your lists if items seem outdated
- CSV files must have the standard IMDb export format with columns: Title, URL, Year, IMDb Rating, Title Type, etc.

## Requirements

- Alfred with Powerpack
- Python 3 (usually pre-installed on macOS)
- IMDb account with exported lists