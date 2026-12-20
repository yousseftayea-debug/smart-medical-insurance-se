# Phase 1 architecture (simple version)

> Phase 1 (Gradio) version. The current Phase 2 architecture is in [TECHNICAL.md](TECHNICAL.md).

```mermaid
flowchart TD
    U[User in browser] --> G[Gradio UI - app.py]
    G --> P[predictor.py - validation and ML]
    P --> M[Saved Polynomial Regression model]
    G --> S[storage.py - SQLite history]
    S --> DB[(Local predictions.db)]
    G --> C[comparison.py]
    C --> P
    G --> A[analytics.py]
    A --> S
```

## Modules

- `app.py`: presentation layer, event callbacks and integration.
- `insurance_app/predictor.py`: validation and prediction using the existing trained model.
- `insurance_app/storage.py`: CRUD subset: insert/list and count of saved demo predictions.
- `insurance_app/comparison.py`: compare two validated hypothetical profiles.
- `insurance_app/analytics.py`: group and visualize stored predictions.
- `tests/`: unit and simple integration checks.

## Deployment note

Phase 1 runs locally. SQLite is file-based and not suited for a stateless production deployment with multiple replicas. For Phase 2 consider a managed persistent database and a secure hosted Gradio service. The app currently has no user accounts or private history; do not enter real personal data.
