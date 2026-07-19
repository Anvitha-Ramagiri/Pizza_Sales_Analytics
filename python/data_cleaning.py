import pandas as pd 
import numpy as np 

print("Loading Dataset") 

df=pd.read_csv("dataset\pizza_sales.csv")
print("\n Dataset Loaded Sucessfully") 

#Basic Information

print("\n Dataset Shape")
print(df.shape) 

print("\n First 5 Records")
print(df.head())

print("\n Last 5 Records")
print(df.tail()) 

print("\n Column Names")
print(df.columns.tolist())

print("\n Data Types")
print(df.dtypes)

print("\n Dataset Info")
print(df.info())  

#Missing Values 
print("\n Missing Values")
missing = df.isnull().sum()
print(missing)
print("\n Total Missing Vlaues:",missing.sum()) 

#Fill missing values if any exist 
if missing.sum() > 0:
    print("\n Handling Missing Values")
    for col in df.columns:
        if df[col].dtype == "object":
            df[col].fillna(df[col].mode()[0],inplace = True)
        else:
            df[col].fillna(df[col].median(),inplace = True)
    print("Missing Values Filled")
else:
    print("No Missing values filled!") 

#Duplicate Records
print("\n Duplicates")
duplicates = df.duplicated().sum()
print("Duplicated Records:",duplicates)
if duplicates > 0:
    df.drop_duplicated(inplace= True)
    print("Duplicate Records Removed")
else:
    print("No Duplicate Reocrds") 

#Convert Date Column 
print("\n Date Conversion")
df["order_date"] = pd.to_datetime(df["order_date"],format = "%d-%m-%Y")
print("order_date Converted Sucessfully!")

#Convert Time Column 
print("\n Time Conversion") 
df["order_time"] = pd.to_datetime(
    df["order_time"],format = "%H:%M:%S"
)
print("order_time Converted Sucessfully!") 

#Feature engineering 
print("\n FEATURE ENGINEERING")

df["Year"] = df["order_date"].dt.year

df["Month"] = df["order_date"].dt.month

df["Month_Name"] = df["order_date"].dt.month_name()

df["Quarter"] = df["order_date"].dt.quarter

df["Day"] = df["order_date"].dt.day

df["Day_Name"] = df["order_date"].dt.day_name()

df["Week"] = df["order_date"].dt.isocalendar().week

df["Hour"] = df["order_time"].dt.hour

print("New Columns Added Successfully.")

#Revenue Validation 
print("\n Revenue Validation")
df["Calculated_Total"] = df["quantity"] * df["unit_price"]
mismatch = df[
    np.round(df["Calculated_Total"], 2) !=
    np.round(df["total_price"], 2)
]
print("Mismatched Records:", len(mismatch)) 

#Statistical Summary
print("\n Numerical Summary")
print(df.describe()) 

print("\n Categorical Summary")
print(df.describe(include='object')) 

#Unique Values
print("\n Unique Values")

print("Pizza Categories:")
print(df["pizza_category"].unique()) 

print("\n Pizza Sales:")
print(df["pizza_size"].unique()) 

print("\n Total Pizza Types:")
print(df["pizza_name"].nunique()) 

#Check Negative Values 
print("\n Negative Values")
negative_quantity = (df["quantity"] < 0).sum()
negative_price = (df["unit_price"] < 0).sum()
negative_total = (df["total_price"] < 0).sum()
print("Negative Quantity :", negative_quantity)
print("Negative Unit Price :", negative_price)
print("Negative Total Price :", negative_total)

#Outlier Detection(IQR)
print("\n Outlier Detection")
Q1 = df["total_price"].quantile(0.25)
Q3 = df["total_price"].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[
    (df["total_price"] < lower) |
    (df["total_price"] > upper)
]
print("Outliers Found:", len(outliers))

#Data Types After Cleaning
print("\n Updated Data Types")
print(df.dtypes) 

#Final Dataset Shape 
print("Final Dataset") 
print("Rows:",df.shape[0])
print("Columns:",df.shape[1]) 

#Save cleaned Dataset 
df.to_csv("cleaned_pizza_sales.csv",index= False)
print("\n Cleaned Dataset Saved Scuccesfully!")

#Project Summary
print("Data Cleaning Completed")
print(f"Original Rows      : {len(df)}")
print(f"Columns            : {df.shape[1]}")
print(f"Missing Values     : {df.isnull().sum().sum()}")
print(f"Duplicate Records  : {df.duplicated().sum()}")
print("Output File        : cleaned_pizza_sales.csv")