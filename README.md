# OFX to CSV Converter

A simple web application to convert OFX (Open Financial Exchange) files to CSV format, designed for ERPNext consultants and financial professionals.

## Features

- Upload OFX files through a user-friendly web interface
- Convert OFX transactions to CSV format
- Download converted CSV files
- Responsive design that works on desktop and mobile devices

## How to Use

1. Visit the deployed application
2. Click "Upload OFX File" or drag and drop your OFX file
3. Click "Convert to CSV"
4. Download your converted CSV file

## Deployment

This application can be deployed to various platforms:

### Deploy to Heroku

1. Create a new Heroku app
2. Connect your GitHub repository
3. Enable automatic deploys
4. Add the following buildpacks:
   - `heroku/python`

### Deploy to Railway

1. Fork this repository
2. Create a new project on Railway
3. Select "Deploy from GitHub"
4. Choose your repository
5. Set the start command to `python app.py`

### Deploy to Render

1. Fork this repository
2. Create a new Web Service on Render
3. Connect your GitHub repository
4. Set the build command to `pip install -r requirements.txt`
5. Set the start command to `gunicorn app:app`

## Local Development

1. Clone this repository:
