import pandas as pd
## Load the dataset (csv)
df = pd.read_csv("C:/Users/abc/Downloads/companies.csv")
#Check for null/empty value
#count missing values per column
print(df.isnull().sum())
#Revome rows with any null values 
df_clean = df.dropna
print(df_clean)
#revome rows where all values are null
df_clean = df.dropna(how='all')
print(df_clean)
#revome empty strings("") as well sometimes datasets have empty strings instead of NaN:
df_clean = df.replace("", pd.NA)
#save the cleaned dataset
#df_clean.to_csv("companies_data.csv", index=False)

#1.import required libraries
import pandas as pd
#2.load your cleaned dataset
#since your file is already cleaned.
#df_clean = pd.read_csv("C:/Users/abc/.spyder-py3/companies_data.csv")
#to check the data
df_clean.head()
df_clean.info()

#check the duplicates in 
df_clean['Company_name'].duplicated().sum()

#3.mean(average)
#mean of one column
df_clean['Avg_salary'].mean()
#mean of all numeriac columns
df_clean.mean(numeric_only=True)

#------------------------------#
###split description into multiple perts
desc_split = df_clean['Description'].str.split('|', expand=True)

# Remove extra spaces
desc_split = desc_split.apply(lambda col: col.str.strip())

#Assign New Column NAMES
df_clean['Industry'] = desc_split[0]
df_clean['Employees'] = desc_split[1]
df_clean['Ownership'] = desc_split[2]
df_clean['Company_Age'] = desc_split[3]
df_clean['Location_Info'] = desc_split[4]

#cLEAN eACH COLUMN(oPTIONAL BUT RECOMMENDED)
#Extract only number of years
df_clean['Company_Age_Years'] = df_clean['Company_Age'].str.extract('(\d+)').astype(float)

#Extract main city (before"+more")
df_clean['City'] = df_clean['Location_Info'].str.split('+').str[0].str.strip()

#Keep only employee number text clean
df_clean['Employees'] = df_clean['Employees'].str.replace('Employees', '', regex=False).str.strip()

#Drop Old Column (Optional)
df_clean.drop(columns=['Description'], inplace=True)

#Final columns You'll Have
#One Short Version (All Together)
desc_split = df_clean['Description'].str.split('|', expand=True).apply(lambda x: x.str.strip())
print(df_clean.columns)

df_clean['Industry'] = desc_split[0]
df_clean['Employees'] = desc_split[1].str.replace('Employees', '', regex=False).str.strip()
df_clean['Ownership'] = desc_split[2]
df_clean['Company_Age'] = desc_split[3]
df_clean['Company_Age_Years'] = df_clean['Company_Age'].str.extract('(\d+)').astype(float)
df_clean['Location_Info'] = desc_split[4]
df_clean['City'] = df_clean['Location_Info'].str.split('+').str[0].str.strip()

df_clean.drop(columns=['Description'], inplace=True)
df_clean.drop(columns=['Company_Age'], inplace=True)
df_clean.drop(columns=['Location_Info'], inplace=True)


import pandas as pd

# Example function to handle the 'k' and other symbols
def clean_currency(value):
    if isinstance(value, str):
        value = value.replace('%', '') # Remove percentage if needed
        if 'k' in value:
            return float(value.replace('k', '')) * 1000
    try:
        return float(value)
    except ValueError:
        return None

# Apply this to your specific column
df_clean['Avg_salary'] = df_clean['Avg_salary'].apply(clean_currency)

df_clean['Total_reviews'] = df_clean['Total_reviews'].apply(clean_currency)

df_clean['Interviews_taken'] = df_clean['Interviews_taken'].apply(clean_currency)

df_clean['Total_jobs_available'] = df_clean['Total_jobs_available'].apply(clean_currency)

df_clean['Total_benefits'] = df_clean['Total_benefits'].apply(clean_currency)

# Now you can safely calculate the mean or median
print(df_clean['Avg_salary'].mean())

#4.median(middle value)
#median of ne column
print(df_clean['Avg_salary'].median())
#median of all numeric columns
df_clean.median(numeric_only=True)

#5. mode ()most frequennt value)
#mode of one column
df_clean['Avg_salary'].mode()

#mode of all columns
df_clean.mode()

#mean,median.mode together (QUICK WAY)
#if youe comns name is salary
mean_salary = df_clean['Avg_salary'].mean()
median_salary = df_clean['Avg_salary'].median()
mode_salary = df_clean['Avg_salary'].mode()
print(mean_salary)
print(median_salary)
print(mode_salary) 


#save the cleaned dataset
df_clean.to_csv("companies_info.csv", index=False)
print('data clean')

#create the database in mySQL and use the database.

#View Table in Python (Using pandas)
#First install connector (if not installed):(pip install mysql-connector-python)

#python code
import mysql.connector
import pandas as pd

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345678",
    database="company"
)

# Query
query = "SELECT * FROM companies_info"

# Load into pandas
df = pd.read_sql(query, conn)

# Show table view
print(df)

conn.close()

#If you want only first 5 rows:
print(df.head())

#check table structure(columns)
#in SQL or in python
print(df.columns)




