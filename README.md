# Titanic Survival Predictor

This project is a beginner-friendly machine learning classification model built using Python and scikit-learn.

The model predicts whether a passenger would survive based on features such as passenger class, gender, age, and ticket fare. It uses a Decision Tree Classifier and evaluates its performance using an Accuracy Score.

## Features

* Predicts passenger survival
* Uses a Decision Tree Classifier
* Train/Test Split for model evaluation
* Accuracy Score calculation
* Interactive user input for predictions
* Data preprocessing by encoding categorical values

## Technologies Used

* Python
* Pandas
* scikit-learn

## How It Works

The project loads a Titanic dataset containing passenger information. Since machine learning models work with numerical data, the gender column is encoded into numbers.

The dataset is then divided into training and testing sets. A Decision Tree model learns patterns from the training data and is evaluated using the testing data.

After training, the user can enter passenger details, and the model predicts whether the passenger is likely to survive.

## Example

Input:

* Passenger Class: 1
* Sex: female
* Age: 30
* Fare: 80

Output:

Prediction: Survived

Accuracy: 1.0

## What I Learned

* Classification in Machine Learning
* Decision Tree Classifier
* Train/Test Split
* Accuracy Score
* Feature selection
* Data preprocessing using encoding
* Making predictions from user input

## Future Improvements

* Use the complete Titanic dataset
* Handle missing values
* Add more passenger features
* Compare multiple classification algorithms
* Build a web interface

## Author

Adithya Prasad
