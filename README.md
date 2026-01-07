# Code Sentimentor

A Django web application that analyzes Python code for "emotional energy" - identifying anxious (deeply nested), aggressive (calculation-heavy), and lazy (poorly named variables) code patterns.

## Features

- Paste Python code and get a visual heatmap of code sentiment
- Analyzes nesting depth, operator density, and variable naming quality
- Clean, responsive web interface
- Django admin for managing code snippets

## Installation

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment: `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Create .env file with your settings (see .env.example)
6. Run migrations: `python manage.py migrate`
7. Run the server: `python manage.py runserver`

## Usage

1. Navigate to the homepage
2. Paste your Python code in the textarea
3. Click "Analyze Code"
4. View the heatmap with color-coded lines indicating sentiment scores

## Project Structure

- `Code_Sentimentor/` - Django project root
  - `analyzer/` - Core analysis app (models, forms, analysis logic)
  - `web/` - Web interface app (views, templates, static files)
- `requirements.txt` - Python dependencies
- `.env` - Environment variables
- `.gitignore` - Git ignore rules
- `README.md` - This file

## Best Practices Implemented

- Environment variable configuration
- Proper Django app structure
- Form validation
- Static file management
- Unit tests
- Admin interface
- Responsive design
- AST-based code analysis