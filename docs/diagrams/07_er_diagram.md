# Entity Relationship Diagram (SQLite)

```mermaid
erDiagram
    USERS ||--o{ PREDICTIONS : "owns"
    USERS {
        INTEGER id PK
        TEXT username UK "3-30 letters, numbers, _"
        TEXT password_hash "salted hash, never the password"
        TEXT created_at
    }
    PREDICTIONS {
        INTEGER id PK
        TEXT created_at
        INTEGER age "18-64"
        TEXT sex "female or male"
        REAL bmi "16-54"
        INTEGER children "0-5"
        TEXT smoker "yes or no"
        TEXT region "4 US regions"
        REAL predicted_charges
        INTEGER user_id FK "NULL only for Phase 1 rows"
    }
```

Every query on predictions from the website filters by `user_id = ?`, and deleting uses `WHERE id = ? AND user_id = ?`, so a user can never read or delete another user's rows.
