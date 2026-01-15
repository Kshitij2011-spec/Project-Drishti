import pandas as pd

# Quick check to see what years are in the enrolment data
enrol = pd.read_csv("data/api_data_aadhar_enrolment/api_data_aadhar_enrolment_0_500000.csv", nrows=10000)
enrol['date'] = pd.to_datetime(enrol['date'], errors='coerce')
enrol['year'] = enrol['date'].dt.year

print("Year distribution in enrolment data:")
print(enrol['year'].value_counts().sort_index())
print(f"\nMin year: {enrol['year'].min()}")
print(f"Max year: {enrol['year'].max()}")
