import csv
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def main():
    with Path(__file__).with_name('data.csv').open() as file:
        rows = list(csv.DictReader(file))
    X = [[float(r[k]) for k in ('temperature', 'vibration', 'speed')] for r in rows]
    y = [int(r['fault']) for r in rows]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    print(f'Simulated test accuracy: {accuracy_score(y_test, model.predict(X_test)):.1%}')
    try:
        values = [float(input('Temperature (C): ')), float(input('Vibration (mm/s): ')), float(input('Motor speed (RPM): '))]
        if not all(0 <= v <= limit for v, limit in zip(values, [150, 30, 3000])):
            print('Input outside demonstration range.')
            return
        result = model.predict([values])[0]
        print('Potential fault' if result else 'Normal operation')
        print('Educational prediction only; not a safety decision.')
    except ValueError:
        print('Please enter valid numbers.')


if __name__ == '__main__':
    main()
