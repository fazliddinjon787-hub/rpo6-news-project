# rpo6-news-project

A Django news application with models for articles and categories and views for displaying recent news.

## Repository structure

`news_app/` contains the application models, views and templates. `news_project/` contains the Django configuration and URL routing. `manage.py` is the Django management entry point. The repository also includes a SQLite database, `db.sqlite3`.

## Development

The settings file says it was generated with Django 5.2.6. No dependency lock file is included; dependencies and local setup still need verification.

After installing the required dependencies in a virtual environment, `python manage.py check` can check the Django configuration. Use a local copy of the database before running migrations.

## Deployment

The checked-in settings are for development: debug mode is enabled and a development secret is included. Do not deploy these settings as-is. Review Django's deployment checklist first.

## License

No license file is currently included. Confirm rights to the code and choose a license before presenting the project as open source.
