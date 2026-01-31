def features_data(df, coluna):
    df["Month"] = df[coluna].dt.month
    df["Week Day"] = df[coluna].dt.day_name()
    return df

def features_ticket(df, coluna):
    df["Ticket Med"] = df[coluna]
    return df
