import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

# to set the visual style for plots

sns.set_theme(style="whitegrid")
plt.rcParams.update({'figure.autolayout': True})

def load_and_preprocess(file_path):
    print("loading data...")
    df = pd.read_csv(file_path)
    

    # Convert hire date to datetime
    df['Hire_date'] = pd.to_datetime(df['Hire_Date'])

    print(f"Dataset Loaded Successfully! Shape: {df.shape}")
    return df

def feature_engineering(df):
    print("Calculating Productivity Metrics...")

    # 1. Base Productivity Metric: Projects Handled relative to Total Hours Worked (Regular + Overtime)
    df['Total_Hours_Weekly'] = df['Work_Hours_Per_Week'] + df['Overtime_Hours']
    
    # Prevent division by zero
    df['Productivity_Score'] = df.apply(
        lambda row: row['Projects_Handled'] / row['Total_Hours_Weekly'] if row['Total_Hours_Weekly'] > 0 else 0, 
        axis=1
    )
    
    # 2. Normalize the Productivity_Score to a 1-10 scale for easier interpretation
    max_prod = df['Productivity_Score'].max()
    df['Productivity_Index (1-10)'] = (df['Productivity_Score'] / max_prod) * 10
    
    return df

def exploratory_data_analysis(df):
    print("\n--- Correlation Analysis ---")
    
    # Select numerical columns for correlation
    numerical_cols = ['Age', 'Years_At_Company', 'Performance_Score', 'Monthly_Salary', 
                      'Work_Hours_Per_Week', 'Projects_Handled', 'Overtime_Hours', 
                      'Sick_Days', 'Remote_Work_Frequency', 'Training_Hours', 
                      'Employee_Satisfaction_Score', 'Productivity_Index (1-10)']
    
    corr_matrix = df[numerical_cols].corr()
    
    # Plotting Correlation Heatmap
    plt.figure(figsize=(12, 8))
    sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
    plt.title("Correlation Matrix of Employee Factors", fontsize=16)
    plt.savefig('correlation_heatmap.png')
    print("Saved: correlation_heatmap.png")
    plt.close()

def plot_key_insights(df):
    print("Generating Insight Visualizations...")
    
    # Insight 1: Average Productivity by Department
    plt.figure(figsize=(12, 6))
    dept_prod = df.groupby('Department')['Productivity_Index (1-10)'].mean().sort_values(ascending=False)
    sns.barplot(x=dept_prod.index, y=dept_prod.values, palette="viridis")
    plt.title("Average Productivity Index by Department", fontsize=14)
    plt.xticks(rotation=45)
    plt.ylabel("Avg Productivity (1-10)")
    plt.savefig('productivity_by_department.png')
    plt.close()

    # Insight 2: The Impact of Overtime on Employee Satisfaction
    plt.figure(figsize=(10, 6))
    sns.lineplot(data=df, x='Overtime_Hours', y='Employee_Satisfaction_Score', color='crimson')
    plt.title("Impact of Overtime Hours on Employee Satisfaction", fontsize=14)
    plt.xlabel("Overtime Hours")
    plt.ylabel("Satisfaction Score (1-5)")
    plt.savefig('overtime_vs_satisfaction.png')
    plt.close()

    # Insight 3: Remote Work Frequency vs Performance Score
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Performance_Score', y='Remote_Work_Frequency', palette="Set2")
    plt.title("Remote Work Frequency Distribution across Performance Scores", fontsize=14)
    plt.xlabel("Performance Score (1-5)")
    plt.ylabel("Remote Work Frequency (%)")
    plt.savefig('remote_vs_performance.png')
    plt.close()

def print_recommendations(df):
    print("\n=======================================================")
    print("          EXECUTIVE SUMMARY & RECOMMENDATIONS          ")
    print("=======================================================\n")
    
    best_dept = df.groupby('Department')['Productivity_Index (1-10)'].mean().idxmax()
    print(f"🏆 Top Performing Department: {best_dept}")
    
    # Find basic insights
    avg_satisfaction = df['Employee_Satisfaction_Score'].mean()
    high_overtime_sat = df[df['Overtime_Hours'] > 20]['Employee_Satisfaction_Score'].mean()
    
    print("\n🔍 Key Findings:")
    print(f"1. Overall Average Satisfaction is {avg_satisfaction:.2f}/5.00")
    print(f"2. For employees with High Overtime (>20 hrs), satisfaction changes to {high_overtime_sat:.2f}/5.00")
    
    print("\n📈 Strategic Recommendations:")
    print("- Optimize Overtime: If high overtime correlates with lower satisfaction/burnout, consider redistributing workloads.")
    print("- Remote Work Flexibility: Review the 'remote_vs_performance.png' chart to see if highly rated employees prefer hybrid/remote setups.")
    print("- Department Benchmarking: Investigate the workflows in the top-performing departments and apply those practices company-wide.")

if __name__ == "__main__":
    file_name = 'Extended_Employee_Performance_and_Productivity_Data.csv'
    
    # Run Pipeline
    df = load_and_preprocess(file_name)
    df = feature_engineering(df)
    
    # Analysis & Plots
    exploratory_data_analysis(df)
    plot_key_insights(df)
    
    # Conclusions
    print_recommendations(df)
    print("\n✅ Analysis Complete! Check your folder for the generated PNG dashboards.")