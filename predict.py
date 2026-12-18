import json
import sys


def estimate_price(mileage, theta0, theta1):
    return theta0 + theta1 * mileage


def load_thetas(path="thetas.json"):
    try:
        with open(path) as f:
            data = json.load(f)
        return float(data["theta0"]), float(data["theta1"])
    except (OSError, ValueError, KeyError):
        return 0.0, 0.0  # pas encore entraîné


def main():
    theta0, theta1 = load_thetas()
    try:
        mileage = float(input("Kilométrage : "))
    except ValueError:
        print("Erreur : entre un nombre.")
        sys.exit(1)
    if mileage < 0:
        print("Erreur : le kilométrage doit être positif.")
        sys.exit(1)
    print(f"Prix estimé : {estimate_price(mileage, theta0, theta1):.2f}")


if __name__ == "__main__":
    main()