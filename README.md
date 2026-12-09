# Coffee Rating Application

A Flask-based web application where users can browse coffee items, rate them from 1 to 5 stars, and view each coffee's average rating and total votes. Ratings are stored in an SQLite database.

## Features

- Displays a list of coffee items with descriptions.
- Allows users to submit a 1–5 star rating.
- Shows the average rating and number of votes for each coffee.
- Stores ratings in an SQLite database.
- Uses a responsive layout for different screen sizes.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
CoffeeRatingApp/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── static/
    └── style.css
```

The `coffee.db` database file is created automatically when the application runs.

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   cd CoffeeRatingApp
   ```

2. Create and activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   python app.py
   ```

5. Open the application in your browser:

   ```text
   http://127.0.0.1:5000
   ```

## Usage

Choose a rating for a coffee item and click **Submit Rating**. The application saves the rating and updates the displayed average and vote count.

## Database

SQLite stores the coffee items and submitted ratings in `coffee.db`. The database is initialized automatically when the app starts.

## Future Improvements

- Add user accounts and prevent duplicate voting.
- Allow users to add new coffee items.
- Add coffee images and sorting by rating.

## Author

Divith
