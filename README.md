# htmx-django-search Project

This project is a Django application that utilizes htmx to provide a dynamic search experience. Users can type in their queries, and the results will update in real-time without requiring a full page reload.

## Features

- Real-time search results using htmx
- Simple and clean user interface
- Easy to set up and extend

## Requirements

- Python 3.x
- Django
- htmx

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd htmx-django-search
   ```

2. **Create a virtual environment:**
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install the required packages:**
   ```
   pip install -r requirements.txt
   ```

4. **Set up the database:**
   ```
   python manage.py migrate
   ```

5. **Run the development server:**
   ```
   python manage.py runserver
   ```

6. **Access the application:**
   Open your web browser and go to `http://127.0.0.1:8000/`.

## Usage

- Navigate to the search page.
- Enter your search query in the input field.
- The results will update dynamically as you type.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.