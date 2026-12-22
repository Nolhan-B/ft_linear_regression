# ft_linear_regression

*This project has been created as part of the 42 curriculum by nbilyj.*

A first step into machine learning: predict the price of a car from its mileage, with a linear regression trained by gradient descent. The maths is written by hand, without NumPy or scikit-learn.

## Usage

Python 3 is enough to train and predict. Only the plot needs `matplotlib`.

```bash
python3 train.py          # trains on data.csv and writes thetas.json
python3 predict.py        # asks for a mileage, prints the estimated price
python3 precision.py      # bonus: MSE, RMSE, MAE and R²
pip install matplotlib
python3 plot.py           # bonus: the data and the regression line
```

`train.py` accepts another file: `python3 train.py other.csv`. Before any training, `predict.py` answers 0, because both parameters start at 0.

## How it works

The model is a straight line:

```
price = theta0 + theta1 * mileage
```

1. **Normalize** the mileages (`(km - mean) / standard deviation`). Without this, values around 100,000 make the gradient descent diverge.
2. **Gradient descent**: 1,000 iterations with a learning rate of 0.1. Both gradients are computed before either parameter changes, so the update is simultaneous.
3. **Denormalize** the parameters, so that `predict.py` works directly with kilometres.

## Results on `data.csv` (24 cars)

| | |
|---|---|
| theta0 | 8499.60 |
| theta1 | -0.021449 |
| RMSE | 667.57 |
| MAE | 557.84 |
| R² | 0.733 |

In other words, a car loses about 21 in price every 1,000 km, and mileage alone explains 73% of the price differences.

## Files

| File | Role |
|---|---|
| `train.py` | reads the CSV, trains, saves the parameters |
| `predict.py` | estimates a price |
| `precision.py` | measures the error of the model |
| `plot.py` | draws the data and the line |
