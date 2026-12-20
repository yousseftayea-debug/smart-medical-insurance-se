# Use Case Diagram

Actors: **Guest** (not logged in) and **Registered User**. The saved ML model and the training data are used by the system; they are not people, so they are shown as supporting systems.

```mermaid
flowchart LR
    guest["👤 Guest"]
    user["👤 Registered User"]
    model[("ML model<br/>best_insurance_model.joblib")]
    data[("Training data<br/>insurance.csv")]

    subgraph system["Smart Medical Insurance web app"]
        direction TB
        UC1(["Register"])
        UC2(["Log in"])
        UC3(["Log out"])
        UC4(["View About the model"])
        UC5(["Estimate yearly charges"])
        UC5a(["Validate the profile"])
        UC5b(["Save estimate to history"])
        UC5c(["Show what-ifs"])
        UC5d(["Show real people like this"])
        UC5e(["Show typical range"])
        UC6(["View my history"])
        UC7(["Download history as CSV"])
        UC8(["Delete one estimate / delete all"])
        UC9(["Compare two profiles"])
        UC10(["View my dashboard"])
        UC11(["Change password"])
        UC12(["Delete my account"])
    end

    guest --- UC1
    guest --- UC2
    guest --- UC4
    user --- UC3
    user --- UC4
    user --- UC5
    user --- UC6
    user --- UC9
    user --- UC10
    user --- UC11
    user --- UC12

    UC5 -. "&lt;&lt;include&gt;&gt;" .-> UC5a
    UC5 -. "&lt;&lt;include&gt;&gt;" .-> UC5b
    UC5c -. "&lt;&lt;extend&gt;&gt;" .-> UC5
    UC5d -. "&lt;&lt;extend&gt;&gt;" .-> UC5
    UC5e -. "&lt;&lt;extend&gt;&gt;" .-> UC5
    UC7 -. "&lt;&lt;extend&gt;&gt;" .-> UC6
    UC8 -. "&lt;&lt;extend&gt;&gt;" .-> UC6
    UC9 -. "&lt;&lt;include&gt;&gt;" .-> UC5a

    UC5 --- model
    UC9 --- model
    UC5d --- data
```

| Use case | Actor | Notes |
|---|---|---|
| Register / Log in | Guest | Password stored only as a salted hash |
| Estimate yearly charges | User | Always validates and saves; optional parts are what-ifs, similar people and typical range |
| View my history, CSV, delete | User | Only the user's own estimates (`WHERE user_id = ?`) |
| Compare two profiles | User | Lists changed inputs; reuses validation |
| View my dashboard | User | Counts all of the user's rows with SQL |
| Change password / delete account | User | Delete also removes all the user's estimates |
| View About the model | Guest and user | Public page with test metrics and limits |
