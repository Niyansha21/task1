import pandas as pd

# Load the dataset with the correct separator
df = pd.read_csv("marketing_campaign.csv", sep='\t')

# Clean column headers: lowercase, no spaces
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Identify missing values (before cleaning)
print("\nMissing Values (Before Cleaning):")
print(df.isnull().sum()[df.isnull().sum() > 0])

# Remove duplicate rows
duplicates_before = df.duplicated().sum()
df.drop_duplicates(inplace=True)
print(f"\nDuplicates removed: {duplicates_before}")
print(f"Shape after removing duplicates: {df.shape}")

# Standardize text columns
for col in df.select_dtypes(include='object'):
    df[col] = df[col].astype(str).str.strip().str.lower()

# Convert 'dt_customer' to datetime and format as dd-mm-yyyy
if 'dt_customer' in df.columns:
    df['dt_customer'] = pd.to_datetime(df['dt_customer'], errors='coerce')
    df['dt_customer'] = df['dt_customer'].dt.strftime('%d-%m-%Y')

# Fill missing values in 'income' with the median
if 'income' in df.columns:
    median_income = df['income'].median()
    df['income'] = df['income'].fillna(median_income)
    print(f"\nFilled missing 'income' values with median: {median_income}")

# Fix data types where possible
for col in df.columns:
    if df[col].dtype == 'object':
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            continue

# Final missing value summary
missing_final = df.isnull().sum()
missing_final = missing_final[missing_final > 0]
if missing_final.empty:
    print("\nNo missing values left in the dataset.")
else:
    print("\nFinal Missing Values After Cleaning:")
    print(missing_final)

# Preview cleaned dataset
print("\nCleaned Dataset (First 5 Rows):")
print(df.head())

# Save cleaned dataset to a new file
df.to_csv("cleaned_marketing_campaign.csv", index=False)



