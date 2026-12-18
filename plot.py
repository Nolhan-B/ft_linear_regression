import csv
import json

import matplotlib.pyplot as plt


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

    lo, hi = min(mileages), max(mileages)
    plt.scatter(mileages, prices, label="Données")
    plt.plot([lo, hi], [theta0 + theta1 * lo, theta0 + theta1 * hi],
             color="red", label="Régression linéaire")
    plt.xlabel("Kilométrage (km)")
    plt.ylabel("Prix")
    plt.title("Prix en fonction du kilométrage")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()