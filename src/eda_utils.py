import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def get_data_summary(df):
    
    info_df = pd.DataFrame({
        'Data Type': df.dtypes,
        'Missing Values': df.isnull().sum(),
        'Missing %': (df.isnull().sum() / len(df)) * 100
    })
    return info_df, df.describe()

def calculate_loss_ratio(df):
    
    overall_ratio = df['TotalClaims'].sum() / df['TotalPremium'].sum()
    
    by_province = df.groupby('Province').apply(lambda x: x['TotalClaims'].sum() / x['TotalPremium'].sum())
    by_vehicle = df.groupby('VehicleType').apply(lambda x: x['TotalClaims'].sum() / x['TotalPremium'].sum())
    by_gender = df.groupby('Gender').apply(lambda x: x['TotalClaims'].sum() / x['TotalPremium'].sum())
    
    return overall_ratio, by_province, by_vehicle, by_gender