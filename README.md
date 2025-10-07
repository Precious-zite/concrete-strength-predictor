# Concrete Compressive Strength Prediction

A Python project to predict the compressive strength of concrete based on mix components using machine learning models.

## Project Overview
This project allows users to input concrete mix parameters (cement, water, aggregates, additives, etc.) and predict the compressive strength of the resulting concrete. It includes:

- Data preprocessing
- Feature selection
- Model training and evaluation
- A Python interface for predictions

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Precious-zite/concrete-strength-predictor.git
cd concrete-strength-predictor
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Command-Line Script
Run the main prediction script:
```bash
python predict_concrete.py --cement 540 --slag 0 --flyash 0 --water 162 --superplasticizer 2.5 --coarseagg 1040 --fineagg 676 --age 28
```

**Arguments:**
- `--cement` : Cement content (kg/m³)
- `--slag` : Slag content (kg/m³)
- `--flyash` : Fly ash content (kg/m³)
- `--water` : Water content (kg/m³)
- `--superplasticizer` : Superplasticizer content (kg/m³)
- `--coarseagg` : Coarse aggregate (kg/m³)
- `--fineagg` : Fine aggregate (kg/m³)
- `--age` : Concrete age (days)

### Optional: Streamlit Interface
If your project includes a Streamlit app:
```bash
streamlit run app.py
```
Open the URL in your browser to input parameters interactively.

## Project Structure
```
concrete-strength-predictor/
│
├── predict_concrete.py       # Main prediction script
├── app.py                    # Streamlit interface (optional)
├── model.pkl                 # Pre-trained ML model (if included)
├── requirements.txt          # Dependencies
├── README.md                 # Project overview
└── data/                     # Example datasets (optional)
```


