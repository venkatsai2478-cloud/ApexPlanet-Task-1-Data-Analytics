#!/usr/bin/env python
# coding: utf-8

# In[4]:


import pandas as pd
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx")
df.head()


# In[5]:


print("Dataset shape:", df.shape)


# In[6]:


print("\nColumn Names:")
print(df.columns.tolist())


# In[7]:


print("\nDataset Information:")
df.info()


# In[8]:


print("\nMissing Values:")
print(df.isnull().sum())


# In[9]:


print("\nDuplicate Records:")
print(df.duplicated().sum())


# In[10]:


print("\nStatistical Summary:")
display(df.describe())


# In[11]:


print("Rows with missing Age:")
display(df[df["Age"].isnull()])


# In[12]:


print("Rows with missing City:")
display(df[df["City"].isnull()])


# In[13]:


print("Repeated Order IDs:")
display(df[df["Order_ID"].duplicated(keep=False)])


# In[16]:


clean_df = df.copy()


# In[17]:


clean_df["Age"] = clean_df["Age"].fillna(
    clean_df["Age"].median()
)


# In[18]:


clean_df["City"] = clean_df["City"].fillna("Unknown")


# In[19]:


print("Missing values after cleaning:")
print(clean_df.isnull().sum())


# In[20]:


clean_df["Order_Date"] = pd.to_datetime(
    clean_df["Order_Date"]
)


# In[21]:


print(clean_df["Order_Date"].dtype)


# In[22]:


display(clean_df[["Order_Date"]].head())


# In[23]:


# Standardize text columns
text_columns = [
    "Gender", "City", "Product", "Category"
]

for col in text_columns:
    clean_df[col] = clean_df[col].str.strip().str.title()


# In[24]:


# Feature Engineering: Create Order Month
clean_df["Order_Month"] = clean_df["Order_Date"].dt.month


# In[25]:


# Display updated data
display(clean_df.head())


# In[26]:


# Check new columns
print("Updated Columns:")
print(clean_df.columns.tolist())


# In[29]:


# Check outliers using IQR method

numeric_columns = [
    "Age", "Quantity", "Unit_Price", "Total_Sales"
]

for col in numeric_columns:
    Q1 = clean_df[col].quantile(0.25)
    Q3 = clean_df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = clean_df[
        (clean_df[col] < lower_limit) |
        (clean_df[col] > upper_limit)
    ]
    print(col, "Outliers:", len(outliers))


# In[30]:


# Display Total_Sales outliers
Q1 = clean_df["Total_Sales"].quantile(0.25)
Q3 = clean_df["Total_Sales"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = clean_df[
    (clean_df["Total_Sales"] < lower_limit) |
    (clean_df["Total_Sales"] > upper_limit)
]

display(outliers)


# In[31]:


data_dictionary = pd.DataFrame({
    "Column_Name": [
        "Order_ID",
        "Order_Date",
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Gender",
        "City",
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Total_Sales",
        "Order_Month"
    ],
    "Meaning": [
        "Unique identification number of each order",
        "Date when the order was placed",
        "Unique identification of the customer",
        "Name or identifier of the customer",
        "Age of the customer",
        "Gender of the customer",
        "City where the customer belongs",
        "Name of the purchased product",
        "Category of the product",
        "Number of units purchased",
        "Price of one unit of product",
        "Total sales amount of the order",
        "Month extracted from the order date"
    ],
    "Business_Relevance": [
        "To identify and track orders",
        "To analyze sales over time",
        "To identify individual customers",
        "To understand customer purchases",
        "To analyze customer age groups",
        "To understand customer demographics",
        "To analyze city-wise sales",
        "To identify popular products",
        "To compare product categories",
        "To measure product demand",
        "To analyze product pricing",
        "To calculate and compare revenue",
        "To analyze monthly sales trends"
    ]
})

display(data_dictionary)


# In[32]:


data_dictionary.to_csv("Data_Dictionary.csv", index=False)

print("Data Dictionary saved successfully!")


# In[33]:


clean_df.to_csv("Cleaned_Dataset.csv", index=False)

print("Cleaned Dataset saved successfully!")
print("Final Dataset Shape:", clean_df.shape)


# In[ ]:




