"""Facts about the saved model (Phase 2 owner: Ahmed)."""

MODEL_NAME = 'Polynomial Regression (degree 2)'
DATASET = 'insurance.csv: public US medical cost data (Kaggle), 1,338 rows'

ROWS_AFTER_CLEANING = 1337
TRAIN_ROWS = 1069
TEST_ROWS = 268

TEST_R2 = 0.883
TEST_MAE = 2867.32
TEST_RMSE = 4646.06
CV_R2 = 0.820

LIMITATIONS = [
    'Trained on US data in US dollars; it does not describe costs in Egypt or other countries.',
    'Predicts medical charges that were paid, not the price of an insurance policy.',
    'Only six inputs; real costs depend on many things it never sees, such as illnesses.',
    'Ages 18 to 64 and BMI 16 to 54 only, the range of the training data.',
    'It uses sex as an input because the data has it; a real insurer may not price on sex '
    '(the US Affordable Care Act forbids it), so this is for learning only.',
]