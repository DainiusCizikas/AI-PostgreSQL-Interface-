import random
import pandas as pd
from faker import Faker

fake = Faker()

def generate_financial_data(records=500):
    departments = ['Sales', 'Marketing', 'R&D', 'G&A', 'IT']
    categories = ['Travel', 'Software', 'Rent', 'Payroll', 'Consulting']

    data = []
    for _ in range(records):
        department = random.choice(departments)
        category = random.choice(categories)
        base_amount = random.randint(1000, 5000)
        actual_amount = base_amount * random.uniform(0.85, 1.15)

        data.append({
            'date': fake.date_between(start_date='-1y', end_date='today'),
            'department': department,
            'category': category,
            'amount': round(actual_amount, 2),
            'description': f"Monthly {category} expense for {department}"
        })

    df = pd.DataFrame(data)
    df.to_csv('financial_actuals.csv', index=False)
    print("CSV Created! 500 rows of fake FP&A data are ready.")

if __name__ == "__main__":
    generate_financial_data()
