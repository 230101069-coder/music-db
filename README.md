# Music Streaming Database

A relational database for a Spotify-like music streaming service, written in SQL (PostgreSQL). The project covers schema design, data loading, data modification and analytical queries.

## Data model

```
genres ──< albums >── artists
             │
             └──< tracks >──< listens >── users
```

| Table | Description |
|-------|-------------|
| `genres` | Music genres (Rock, Pop, ...) |
| `artists` | Artists with country |
| `albums` | Albums, each linked to an artist and a genre |
| `tracks` | Tracks, each linked to an album (duration, explicit flag) |
| `users` | Listeners with subscription type (`free` / `premium`) |
| `listens` | Listening history: which user played which track, when, and for how many seconds |

`listens` is the link table that implements the many-to-many relationship between users and tracks.

## Integrity rules

- Primary keys (`SERIAL`) on every table
- Foreign keys with `ON DELETE CASCADE` (deleting an artist removes their albums and tracks)
- `UNIQUE` and `NOT NULL` constraints
- `CHECK` constraints (track duration > 0, subscription is `free` or `premium`)
- Indexes on `listens(user_id)`, `listens(track_id)`, `listens(listened_at)` for faster queries

## Files

| File | Purpose |
|------|---------|
| `01_schema.sql` | Creates tables, constraints and indexes |
| `02_data.sql` | Inserts sample data (real catalog, synthetic users and listens) |
| `03_dml.sql` | INSERT / UPDATE / DELETE examples |
| `04_queries.sql` | 21 analytical queries |
| `DEFENSE_NOTES_ru.md` | Defense notes (in Russian) |

## How to run

```bash
createdb music_db
psql -d music_db -f 01_schema.sql
psql -d music_db -f 02_data.sql
psql -d music_db -f 03_dml.sql
psql -d music_db -f 04_queries.sql
```

## SQL techniques used

- `JOIN` (INNER, LEFT) across up to 4 tables
- `GROUP BY`, `HAVING`, aggregate functions
- Subqueries and CTEs (`WITH`)
- Window functions: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`, running totals
- `CASE`, `NULLIF`, `UNION`

## Sample findings

- Premium users listen noticeably more than free users
- Listening activity peaks in the evening
- Some tracks in the catalog were never played
