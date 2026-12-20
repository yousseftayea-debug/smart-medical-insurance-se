# Architecture and Deployment

## Component (layered) view

```mermaid
flowchart TB
    subgraph client["Client"]
        browser["Web browser<br/>HTML templates + style.css"]
    end
    subgraph web["Presentation layer: Flask"]
        app["app.py create_app()"]
        bps["Blueprints: auth, predict, history,<br/>compare, dashboard, account, about"]
        tpl["Jinja templates"]
    end
    subgraph logic["Business layer: insurance_app"]
        pred["predictor.py"]
        cmp["comparison.py"]
        ana["analytics.py"]
        sim["similar.py"]
        info["model_info.py"]
        usr["users.py"]
        sto["storage.py"]
    end
    subgraph data["Data layer"]
        db[("SQLite<br/>users, predictions")]
        mdl[("best_insurance_model.joblib")]
        csv[("insurance.csv")]
    end
    browser <-- "HTTP (forms, pages)" --> bps
    app --> bps --> tpl
    bps --> pred & cmp & ana & sim & info & usr & sto
    pred --> mdl
    sim --> csv
    usr --> db
    sto --> db
    ana --> db
```

## CI/CD and deployment view

```mermaid
flowchart LR
    dev["Developer<br/>feature branch"] -- "push / Pull Request" --> gh["GitHub repository"]
    gh --> ci["GitHub Actions<br/>install + pytest"]
    ci -- "tests fail" --> stop["No merge, no deploy"]
    ci -- "tests pass on main" --> cd["Deploy job"]
    cd --> host["Cloud host from the GitHub Student Pack<br/>Python web app + gunicorn"]
    host --> disk[("Persistent disk<br/>SQLite database")]
    users["Users' browsers"] -- "HTTPS" --> host
```

> The deploy job and the hosting service are planned; update this view with the real service name and the live link once the deployment is done.
