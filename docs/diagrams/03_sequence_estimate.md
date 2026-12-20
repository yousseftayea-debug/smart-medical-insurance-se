# Sequence Diagram: Estimate yearly charges

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant B as Browser
    participant P as routes/predict.py
    participant L as login_required (routes/auth.py)
    participant PR as insurance_app/predictor.py
    participant M as Saved model (joblib)
    participant ST as insurance_app/storage.py
    participant DB as SQLite (predictions)
    participant SI as insurance_app/similar.py
    participant AN as insurance_app/analytics.py

    U->>B: Fill the 6 inputs, press "Estimate and save"
    B->>P: POST /
    P->>L: is g.user set?
    alt not logged in
        L-->>B: redirect to /login
    end
    P->>PR: validate_customer(**form)
    alt invalid value
        PR-->>P: ValueError
        P-->>B: predict.html + error (400), nothing saved
    end
    P->>PR: predict(customer)
    PR->>M: load_model() (cached once)
    PR->>M: model.predict(row)
    M-->>PR: charges
    P->>ST: save_prediction(customer, charges, user_id)
    ST->>DB: INSERT ... VALUES (?, ?, ...)
    P->>PR: explain_estimate(customer)
    PR->>M: predict with one input changed
    P->>SI: similar_people(customer)
    SI-->>P: count and average from insurance.csv
    P->>AN: typical_range(charges)
    AN-->>P: low / high (± MAE)
    P-->>B: predict.html with estimate, range, similar people, what-ifs
```
