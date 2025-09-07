# News Category Classification Project

A machine learning project that classifies news articles into different categories based on headlines and descriptions.

## Project Overview

This project uses Natural Language Processing (NLP) and machine learning to automatically categorize news articles. It processes news headlines and descriptions, applies text preprocessing techniques, and uses a Multinomial Naive Bayes classifier to predict the category.

## Features

- **Text Preprocessing**: Cleaning, lemmatization, and sentiment analysis
- **Machine Learning**: Multinomial Naive Bayes classifier with TF-IDF features
- **Web Interface**: Both Flask and Streamlit applications for easy interaction
- **Real-time Prediction**: Input text and get instant category predictions

## Dataset

The model is trained on the News Category Dataset v3, which contains news articles with their categories.

## Installation

1. Clone the repository:
`ash
git clone <your-repo-url>
cd news-category-classifier
`

2. Install dependencies:
`ash
pip install -r requirements_clean.txt
`

3. Download NLTK data:
`python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
`

## Usage

### Running the Streamlit App
`ash
streamlit run streamlit_app.py
`

### Running the Flask App
`ash
python ccapp.py
`

### Using the Jupyter Notebook
Open cc.ipynb to explore the complete machine learning pipeline, including:
- Data loading and exploration
- Text preprocessing
- Model training
- Evaluation and testing

## Model Performance

The model achieves good performance on news category classification tasks using TF-IDF features and Multinomial Naive Bayes.

## File Structure

`
 cc.ipynb                 # Main development notebook
 streamlit_app.py         # Streamlit web application
 ccapp.py                 # Flask web application
 templates/
    index.html          # HTML template for Flask app
 model.pkl               # Trained ML model
 v.pkl                   # Category mapping dictionary
 News_Category_Dataset_v3.json  # Training dataset
 requirements_clean.txt  # Project dependencies
`

## Technologies Used

- **Python**: Core programming language
- **scikit-learn**: Machine learning library
- **NLTK**: Natural language processing
- **Streamlit**: Web application framework
- **Flask**: Web framework
- **pandas**: Data manipulation
- **seaborn/matplotlib**: Data visualization

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
