**Name:** Cian O'Sullivan  
**Date:** 8 December 2026  
**Task:** Django – Sticky Notes Application Part 1

## 1. Preserving state across HTTP requests

HTTP is stateless, which means each request is handled separately and a website does not automatically remember who made the previous request. To recognise a returning browser, a website can use a cookie. Django usually puts a session ID in that cookie, and the browser sends it with later requests to the same site. The ID lets Django find the session data stored on the server; the cookie usually contains the ID rather than the session data itself.

Django's `SessionMiddleware` checks the session ID and makes the session available to a view through `request.session`. After a user logs in, Django can use the session to remember which user is making later requests. The app can then use that identity to decide which pages or data the user may access. For example, a sticky-notes app could show a user their own notes about Man United matches. The session does not automatically record every page visited or action taken: the app must be written to save any extra information it wants to remember. Session data and cookies should also be protected so other people cannot misuse them.

## 2. Migrating Django to MariaDB

Django migrations are versioned instructions for changing a database schema. To use MariaDB, first install and run a MariaDB server, create the application database, and create a database account with the permissions Django needs. Install a supported Python database driver, such as `mysqlclient`, in the project's virtual environment. In `settings.py`, change the default database engine to Django's MySQL backend (`django.db.backends.mysql`) and provide the database name, user, password, host, and port. Keep credentials out of source control. Before applying changes, make a database backup and check that the installed Django and MariaDB versions are supported. Run `python manage.py showmigrations` to see which migrations are applied, then `python manage.py makemigrations` if model changes have not yet been recorded. Run `python manage.py migrate` to apply the migration files to MariaDB; Django creates or alters tables in dependency order and records applied migrations in `django_migrations`. Finally, check the command output, inspect the database tables, and run the application against the new database. For example, the `Note` model should have a table containing title and content fields. SQLite and MariaDB differ in behavior, so the app should be checked after switching databases rather than assuming it will behave identically.

## Sources consulted

- [Django 5.2: How to use sessions](https://docs.djangoproject.com/en/5.2/topics/http/sessions/)
- [RFC 6265: HTTP State Management Mechanism](https://www.rfc-editor.org/rfc/rfc6265)
- [Django 5.2: Installing Django and choosing a database](https://docs.djangoproject.com/en/5.2/topics/install/)
- [Django 5.2: MySQL and MariaDB database notes](https://docs.djangoproject.com/en/5.2/ref/databases/#mysql-notes)
