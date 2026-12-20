# Class Diagram

The code is written as Python **modules of functions** (Flask style), not big classes. In UML each module is shown as a class with the `<<module>>` stereotype, its public functions as operations, and the two database tables as entities.

```mermaid
classDiagram
    direction LR

    class FlaskApp {
        <<module app.py>>
        +create_app(test_config) Flask
    }
    class AuthRoutes {
        <<blueprint routes/auth.py>>
        +register()
        +login()
        +logout()
        +login_required(view)
        +load_logged_in_user()
    }
    class PredictRoutes {
        <<blueprint routes/predict.py>>
        +index()
    }
    class HistoryRoutes {
        <<blueprint routes/history.py>>
        +index()
        +download()
        +delete(prediction_id)
        +clear()
    }
    class CompareRoutes {
        <<blueprint routes/compare.py>>
        +index()
    }
    class DashboardRoutes {
        <<blueprint routes/dashboard.py>>
        +index()
    }
    class AccountRoutes {
        <<blueprint routes/account.py>>
        +index()
        +password()
        +delete()
    }
    class AboutRoutes {
        <<blueprint routes/about.py>>
        +index()
    }

    class Predictor {
        <<module predictor.py>>
        +load_model() (model, features)
        +validate_customer(age, sex, bmi, children, smoker, region) dict
        +predict(customer) float
        +format_customer_summary(customer) str
        +explain_estimate(customer) list
    }
    class Storage {
        <<module storage.py>>
        +init_db(path)
        +save_prediction(customer, charges, path, user_id) int
        +get_history(limit, path, user_id) list
        +count_predictions(path, user_id) int
        +export_history_csv(output_path, limit, path, user_id) Path
        +delete_prediction(prediction_id, user_id, path) bool
        +clear_history(user_id, path) int
    }
    class Users {
        <<module users.py>>
        +validate_new_user(username, password, confirm) str
        +create_user(username, password, path) int
        +verify_user(username, password, path) dict
        +get_user(user_id, path) dict
        +change_password(user_id, current, new, confirm, path)
        +delete_user(user_id, password, path)
    }
    class Comparison {
        <<module comparison.py>>
        +compare(first, second) dict
        +changed_fields(first, second) list
        +changes_text(fields) str
    }
    class Analytics {
        <<module analytics.py>>
        +get_summary(path, user_id) dict
        +make_region_chart(summary) Figure
        +make_smoker_chart(summary) Figure
        +figure_to_base64(fig) str
        +typical_range(charges, error) dict
    }
    class Similar {
        <<module similar.py>>
        +load_data() DataFrame
        +similar_people(customer, window) dict
    }
    class ModelInfo {
        <<module model_info.py>>
        +TEST_R2 = 0.883
        +TEST_MAE = 2867.32
        +TEST_RMSE = 4646.06
        +LIMITATIONS
    }

    class User {
        <<entity users table>>
        +int id
        +str username
        +str password_hash
        +str created_at
    }
    class Prediction {
        <<entity predictions table>>
        +int id
        +str created_at
        +int age
        +str sex
        +float bmi
        +int children
        +str smoker
        +str region
        +float predicted_charges
        +int user_id
    }

    FlaskApp --> AuthRoutes : registers
    FlaskApp --> PredictRoutes : registers
    FlaskApp --> HistoryRoutes : registers
    FlaskApp --> CompareRoutes : registers
    FlaskApp --> DashboardRoutes : registers
    FlaskApp --> AccountRoutes : registers
    FlaskApp --> AboutRoutes : registers

    AuthRoutes ..> Users
    AccountRoutes ..> Users
    PredictRoutes ..> Predictor
    PredictRoutes ..> Storage
    PredictRoutes ..> Similar
    PredictRoutes ..> Analytics
    HistoryRoutes ..> Storage
    CompareRoutes ..> Comparison
    DashboardRoutes ..> Analytics
    AboutRoutes ..> ModelInfo
    Comparison ..> Predictor
    Analytics ..> ModelInfo
    Users ..> Storage : init_db

    Users ..> User : reads / writes
    Storage ..> Prediction : reads / writes
    User "1" --> "0..*" Prediction : owns
```
