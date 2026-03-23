# Salary Prediction AIML

A simple project to predict salaries based on years of experience using machine learning (Linear Regression).

## Project Structure

- `train_model.py`: Script to train the regression model and save it as `model.pkl`.
- `app.py`: Flask API to serve predictions.
- `app_ui.py`: Streamlit dashboard for interactive predictions.
- `requirements.txt`: Python dependencies.

## Setup Instructions

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/nishimshah/salary-prediction-aiml.git
    cd salary-prediction-aiml
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    .\venv\Scripts\Activate.ps1  # Windows
    # or
    source venv/bin/activate  # Mac/Linux
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Train the model**:
    ```bash
    python train_model.py
    ```

5.  **Run the App**:
    - **Streamlit UI**: `streamlit run app_ui.py`
    - **Flask API**: `python app.py`

## Technologies Used
- Python
- Scikit-learn (Linear Regression)
- Pandas
- Streamlit
- Flask
