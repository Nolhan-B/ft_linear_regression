import csv
import json
import sys

LEARNING_RATE = 0.1
ITERATIONS = 1000


def estimate_price(mileage, theta0, theta1):
    return theta0 + theta1 * mileage


def load_data(path):
    mileages, prices = [], []
    with open(path, newline="") as f:
        reader = csv.reader(f)
        next(reader)  # en-tête
        for row in reader:
            mileages.append(float(row[0]))
            prices.append(float(row[1]))
    return mileages, prices


def train(x, y):
    m = len(x)
    theta0, theta1 = 0.0, 0.0
    for _ in range(ITERATIONS):
        sum0 = sum(estimate_price(x[i], theta0, theta1) - y[i] for i in range(m))
        sum1 = sum((estimate_price(x[i], theta0, theta1) - y[i]) * x[i] for i in range(m))
        tmp0 = LEARNING_RATE * sum0 / m
        tmp1 = LEARNING_RATE * sum1 / m
        # mise à jour simultanée : les deux tmp sont calculés avant
        theta0 -= tmp0
        theta1 -= tmp1
    return theta0, theta1


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data.csv"
    try:
        mileages, prices = load_data(path)
    except (OSError, ValueError, IndexError) as e:
        print(f"Erreur de lecture de {path}: {e}")
        sys.exit(1)

    # normalisation des km : x = (km - moyenne) / écart-type
    m = len(mileages)
    mean = sum(mileages) / m
    std = (sum((k - mean) ** 2 for k in mileages) / m) ** 0.5
    x = [(k - mean) / std for k in mileages]

    t0, t1 = train(x, prices)

    # dénormalisation : price = t0 + t1 * (km - mean) / std
    theta1 = t1 / std
    theta0 = t0 - t1 * mean / std

    with open("thetas.json", "w") as f:
        json.dump({"theta0": theta0, "theta1": theta1}, f)
    print(f"theta0 = {theta0:.4f}, theta1 = {theta1:.6f}")


if __name__ == "__main__":
    main()