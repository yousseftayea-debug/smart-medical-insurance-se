# Sequence Diagram: Register and Log in

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant B as Browser (HTML form)
    participant A as routes/auth.py
    participant S as insurance_app/users.py
    participant DB as SQLite (users table)

    U->>B: Fill username, password, repeat password
    B->>A: POST /register
    A->>S: validate_new_user(username, password, confirm)
    alt invalid input
        S-->>A: ValueError (message)
        A-->>B: register.html + error (400)
    else valid
        A->>S: create_user(username, password)
        S->>S: generate_password_hash(password)
        S->>DB: INSERT INTO users (username, password_hash)
        alt username taken
            DB-->>S: IntegrityError (UNIQUE)
            S-->>A: ValueError "already taken"
            A-->>B: register.html + error (400)
        else saved
            A-->>B: redirect to /login
        end
    end

    U->>B: Fill username and password
    B->>A: POST /login
    A->>S: verify_user(username, password)
    S->>DB: SELECT id, password_hash WHERE username = ?
    S->>S: check_password_hash(...)
    alt wrong username or password
        A-->>B: login.html "Wrong username or password" (401)
    else correct
        A->>A: session.clear() then session[user_id] = id
        A-->>B: redirect to the requested local page, or /
    end
```
