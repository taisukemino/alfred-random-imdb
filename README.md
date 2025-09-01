# Alfred Random IMDb

An Alfred workflow that randomly selects and opens movies/shows from your IMDb export.

## Features

- Pick random items from your combined IMDb list
- Shows title, year, rating, and content type  
- Opens directly in your default browser
- Configurable CSV source
- Error logging for troubleshooting

## Setup

1. **Export your IMDb lists:**
   - Go to your IMDb watchlist, ratings, or custom lists
   - Click the "..." menu → "Export this list"
   - Save as CSV files
   - **Important:** You'll need to re-export your lists whenever you update them, as IMDb's API doesn't support fetching list contents programmatically

2. **Install the workflow:**
   - Double-click the `alfred-random-imdb.alfredworkflow` file
   - Alfred will automatically import it

3. **Configure (optional):**
   - The workflow includes a combined CSV with sample data
   - To use your own: Right-click workflow → Configure → Set "Custom CSV Path"
   - Example: `~/Downloads/my_imdb_export.csv`
   - **Note:** The `csv/` folder contains my personal IMDb exports and is included for demonstration purposes

## Usage

- `imdb` - Random movie/show from your IMDb list

## Troubleshooting

- Check `~/.alfred_random_imdb.log` for error messages
- Ensure your CSV has standard IMDb export format
- Re-export your lists if items seem outdated
- Required CSV columns: Title, URL, Year, IMDb Rating, Title Type

## Requirements

- Alfred with Powerpack
- Python 3 (pre-installed on macOS)
- IMDb account with exported lists