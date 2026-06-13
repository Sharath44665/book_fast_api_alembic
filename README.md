# How to get Started with alembic

### 1. Initialize Alembi

``` bash
alembic init alembic
```

### 2. Configure alembic.ini

Update the `sqlalchemy.url` in `alembic.ini` to match your database URL:

``` ini
sqlalchemy.url = mariadb+mariadbconnector://sharath:localdb%%4044665@localhost/fastapidb
```

### 3. Configure alembic/env.py

Update `env.py` to import your models and database setup:

``` py
import sys
import os
from app.database import Base  # Import your Base from app.database
from app.models import Book  # Import your models

config = context.config # replace
target_metadata = Base.metadata # replace
```

### 4. Create the First migration

``` bash
alembic revision --autogenerate -m "create_books_table"
```

above code generates migration file in `alembic/versions/`.

### 5. Apply Migrations

``` bash
alembic upgrade head
```

### 6. (Optional) change the code

- change the codes in `models.py` and `bookSchema.py`
- apply point 4 and 5
- run the application

**Other userful commands:**

shows DB revision(s)👇:

``` bash
alembic current --verbose
```

If DB has extra/unknown revisions (common when DB was migrated elsewhere)👇:

``` bash
alembic stamp head
```

