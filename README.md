## Running Time Prediction Using Polynomial Regression

# Assessment Overview
  This Assessment uses Machine Learning to predict the running times using Polynomial Regression. The model was trained by using a public running dataset. It also uses Fernet encryption to protect the private dataset. The encrypted data is decrypted in memory when the program runs. 

# Objective 
  1. Apply Polynomial Regression to predict running times.
  2. Train the model using public running dataset
  3. Compare the predicted running times with the actual running times
  4. Evaluate the model performance using the Mean Absolute Error (MAE), Mean Squared Error (MSE) and the R² score.
  5. Protect the private data using Fernet encryption.

# Technologies that was Used
  Python,
  Pandas,
  NumPy,
  Scikit-learn,
  Cryptography (Fernet),
  Excel 

# Machine Learning Model 
  PolynomialFeatures (degree 2),
  LinearRegression

# Model Evaluation 
  Mean Absolute Error (MAE): It measures the average difference between the predicted and actual running times. 
  Mean Squared Error (MSE): It measures the average squared prediction error
  R² Score: It measures how well the model shows the variation in the running times. Having a negative score means that the model performs bad than predicting the average actual running times
