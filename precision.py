import csv
import json


def load_data(path="data.csv"):
    mileages, prices = [], []
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            mileages.append(float(row[0]))
            prices.append(float(row[1]))
    return mileages, prices


def load_thetas(path="thetas.json"):
    with open(path) as f:
        data = json.load(f)
    return float(data["theta0"]), float(data["theta1"])


def main():
    try:
        mileages, prices = load_data()
        theta0, theta1 = load_thetas()
    except (OSError, ValueError, KeyError, IndexError) as e:
        print(f"Erreur : {e} (lance d'abord train.py)")
        return

    m = len(prices)
    predictions = [theta0 + theta1 * k for k in mileages]
    errors = [predictions[i] - prices[i] for i in range(m)]

    mse = sum(e ** 2 for e in errors) / m
    mae = sum(abs(e) for e in errors) / m
    mean_price = sum(prices) / m
    ss_tot = sum((p - mean_price) ** 2 for p in prices)
    ss_res = sum(e ** 2 for e in errors)
    r2 = 1 - ss_res / ss_tot

    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {mse ** 0.5:.2f}")
    print(f"MAE  : {mae:.2f}")
    print(f"R²   : {r2:.4f}")


if __name__ == "__main__":
    main()