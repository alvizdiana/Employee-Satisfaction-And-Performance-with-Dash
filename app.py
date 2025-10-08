# Import packages
from dash import Dash, html, dcc, callback, Output, Input
import dash
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# Incorporate data
df = pd.read_csv('Extended_Employee_Performance_and_Productivity_Data.csv')

# Terapkan ke kolom 'nilai', misalnya ke kelipatan 10
df['Employee_Satisfaction_Range'] = df['Employee_Satisfaction_Score'].apply(round)

df['Hire_Date'] = pd.to_datetime(df['Hire_Date'])

# Ekstrak tahun dari Hire_Date
df['Hire_Year'] = df['Hire_Date'].dt.year

# Hitung jumlah karyawan per tahun
hire_counts = df.groupby(['Hire_Year', 'Department']).size().reset_index(name='Jumlah_Karyawan')

# Monthly Salary Range
salary_bins = [3000, 4000, 5000, 6000, 7000, 8000, 10000]
salary_labels = ['3000-3999', '4000-4999', '5000-5999', '6000-6999', '7000-7999', '>=8000']
df['Monthly_Salary_Range'] = pd.cut(df['Monthly_Salary'], bins=salary_bins, labels=salary_labels)

# Overtime hours Range
ovh_bins = [1, 10, 20, 100]
ovh_labels = ['<= 10 Hours', '11 - 20 Hours', '> 20 Hours']
df['Overtime_Hours_Range'] = pd.cut(df['Overtime_Hours'], bins=ovh_bins, labels=ovh_labels)

# Remote Work Frequency Range
rwf_bins = [0, 25, 50, 75, 100]
rwf_labels = ['25%', '50%', '75%', '100%']
df['Remote_Work_Percentage'] = pd.cut(df['Remote_Work_Frequency'], bins=rwf_bins, labels=rwf_labels)

# Team Range
team_bins = [1, 10, 20]
team_labels = ['<= 10 Members', '> 10 Members']
df['Team_Range'] = pd.cut(df['Team_Size'], bins=team_bins, labels=team_labels)

# Work Hours Range
whpw_bins = [29, 40, 50, 60]
whpw_labels = ['30 - 40 H', '41 - 50 H', '> 50 H']
df['Work_Hours_Range'] = pd.cut(df['Work_Hours_Per_Week'], bins=whpw_bins, labels=whpw_labels)

# Project Handled Range
prohand_bins = [0, 10, 20, 30, 40, 100]
prohand_labels = ['1 - 10', '11 - 20', '21 - 30', '31 - 40', '> 40']
df['Project_Handled_Range'] = pd.cut(df['Projects_Handled'], bins=prohand_bins, labels=prohand_labels)

# Sick Days Range
sickd_bins = [0, 2, 5, 10, 20]
sickd_labels = ['<= 2', '3 - 5', '6 - 10', '> 10']
df['Sick_Days_Range'] = pd.cut(df['Sick_Days'], bins=sickd_bins, labels=sickd_labels)

# Training Hours Range
trainingh_bins = [0, 10, 30, 50, 70, 90, 100]
trainingh_labels = ['<= 10', '11 - 30', '31 - 50', '51 - 70', '71 - 90', '> 90']
df['Training_Hours_Range'] = pd.cut(df['Training_Hours'], bins=trainingh_bins, labels=trainingh_labels)

# Remote Work Precentage
df['Promotion_Frequency'] = df['Promotions'].map({0: 'rendah', 1: 'sedang', 2: 'tinggi'})

# Definisikan rentang dan label
bins = [19, 30, 40, 50, 100]
labels = ['20-30', '31-40', '41-50', '> 50']
df['Age_Range'] = pd.cut(df['Age'], bins=bins, labels=labels)

# Hitung jumlah per usia
counts_age = df['Age_Range'].value_counts().reset_index()
counts_age.columns = ['Age_Range', 'Total_Age']

# Hitung jumlah per department
counts_department = df['Performance_Score'].value_counts().reset_index()
counts_department.columns = ['Performance_Score', 'Total_Department']

# Hitung jumlah per rentang gaji
counts_salary = df['Monthly_Salary_Range'].value_counts().reset_index()
counts_salary.columns = ['Monthly_Salary_Range', 'Total_Salary']

# Initialize the app
external_stylesheets = [dbc.themes.CERULEAN]
app = Dash(__name__, title = "Employee Analyst System", external_stylesheets=external_stylesheets)

# App layout
app.layout = dbc.Container([
    dbc.Row([
        html.Div('Monthly Salary Range vs Performance Score & Department', className='text-primary text-center fs-3 mb-3 mt-3')
    ]),
    
    dbc.Row([
        dbc.Col([
            dcc.Loading(
                id="loading-2",
                type="default",
                children=[
                    dcc.Graph(figure=px.scatter(df, x='Performance_Score', y='Monthly_Salary', color='Job_Title', color_discrete_sequence=px.colors.qualitative.Set1_r, symbol='Job_Title'), id='scatterplots')
                ])
        ])
    ]),
    dbc.Row([
            html.Div('The distribution of employee salaries affects and is influenced by each employee\'s performance scores; however, on the other hand, an employee\'s position also plays a significant role in this salary distribution. Regardless of the performance scores, the highest salaries are given to managers and engineers, followed sequentially by consultants, developers, specialists, analysts, and finally, technicians who have the lowest monthly salary range.', className='text-justify fs-6 border border-3 border-primary rounded mb-5')
        ]),
    
    dbc.Row([
            html.Div('Employee Performance and Satisfaction', className='text-primary text-center fs-3 mb-3 mt-3')
        ]),
    
    dbc.Row([
        dcc.Loading([
            dbc.RadioItems(options=[{"label": x, "value": x} for x in[ 'Performance_Score', 'Employee_Satisfaction_Range']],
                    value='Performance_Score',
                    inline=True,
                    id='try-subplots-radioitems',
                    className='mb-3 text-center'),
            html.Br(),
            dcc.Graph(id='try-subplots')
        ])
    ]),  
    dbc.Row([
        html.Div(id='keterangan1', className='text-justify fs-6 border border-3 border-primary rounded mb-5')
    ]),
    
    dbc.Row([
            html.Div('Resigned Factors', className='text-primary text-center fs-3 mb-3 mt-3')
        ]),
    
    dbc.Row([
        dbc.RadioItems(options=[{"label": x, "value": x} for x in['Employee_Satisfaction_Range', 'Performance_Score', 'Age_Range', 'Monthly_Salary_Range', 'Overtime_Hours_Range', 'Remote_Work_Frequency', 'Team_Range', 'Work_Hours_Range','Project_Handled_Range','Years_At_Company', 'Sick_Days_Range', 'Training_Hours_Range', 'Promotions']],
                    value='Employee_Satisfaction_Range',
                    inline=True,
                    id='my-radio-buttons-resigned',
                    className='mb-3 text-center')
    ]), 
    dbc.Row([
        dbc.Col([
            dcc.Loading(
                id="loading-1",
                type="default",
                children=[
                    dcc.Graph(figure={}, id='bar-chart-resigned')
                ])
        ])
    ]),
    dbc.Row([
        html.Div(id='keterangan_resign', className='text-justify fs-6 border border-3 border-primary rounded mb-3')
    ]),
    
    dbc.Row([html.Div('Conclusion', className='text-primary text-center fs-3 mb-3 mt-3')]),
    dbc.Row([
        html.Ul([
            html.Li('The only factor that shows a significant influence on employee performance is the monthly salary range, while employee satisfaction levels tend to be moderate (neither very satisfied nor very dissatisfied), and no factor has a significant impact on employee satisfaction levels.'),
            html.Li('The employee age range shows the most visible pattern, namely that older employees (>50) have a greater chance of resigning, and the likelihood of resignation decreases as the employee age range decreases. When related to the length of time employees have been at the company, most employees who resigned are those who have worked for 10 years. This shows that age and tenure at the company influence the decision to resign.'),
            html.Li('The second factor that indicates an influence on employees\' resignation decisions is promotion. Employees with 0 promotions have the highest chance of resigning, followed by those with 1 promotion, and those with 2 promotions have the lowest chance of resigning.'),
            html.Li('Other factors such as monthly salary range, which is related to position and employee performance, may also influence resignation decisions. It was found that most employees who resigned are in the groups with performance scores of 4, 1, and 3 and are in the mid-to-high salary range (4000-4999, 5000-5999, and 7000-7999). Most likely, employees with good performance (scores 3 & 4) but in positions with mid-to-high monthly salaries feel they deserve higher pay, so they choose to resign and look for jobs with higher salaries. Meanwhile, employees with low performance (score 1) may feel unsuitable for their jobs, so they also choose to resign. However, this still needs further research for more accurate and in-depth conclusions.'),
            ])
        ], className='text-justify fs-6 border border-3 border-primary rounded p-5 mb-5'),
    
    dbc.Row([html.Div('Suggestion', className='text-primary text-center fs-3 mb-3 mt-3')]),
    dbc.Row([
        html.Ul([
            html.Li('Seeing that the monthly salary range is the only factor that has a significant influence on employee performance, the company needs to evaluate and review the existing salary structure and provide salary transparency and performance appraisal to employees. This aims to ensure that the salary given matches the employee\'s work performance, thus motivating employees to work better and increasing the company\'s overall productivity.'),
            html.Li('The decision for employees to resign based on age and tenure at the company is beyond the company\'s control. However, the company can take a proactive approach by providing programs that support employee welfare, such as health programs, self-development training, and attractive retirement programs. This can help increase employee loyalty and reduce resignation rates, especially for employees who have worked for a long time.'),
            html.Li('Regarding promotion factors, the company needs to ensure that the promotion process is carried out fairly and transparently, and provide equal opportunities for all employees to develop and be promoted. In addition, the company needs to review the allocation of training time and skill development for employees so that they are ready to take on greater responsibilities. Thus, employees will feel valued and motivated to stay at the company.'),
            html.Li('Just as reviewing salary provision for employees will influence employee performance, this solution can also be applied to minimize the chance of employee resignation. In addition, the company also needs to provide transparency regarding salary and bonuses (if possible) to employees with good performance, so that employees feel valued and motivated to stay at the company.'),
            ])
        ], className='text-justify fs-6 border border-3 border-primary rounded p-5 mb-5'),
     
], fluid=False)

# try subplots
@callback(
    Output('try-subplots', 'figure'),
    Output('keterangan1', 'children'),
    Input('try-subplots-radioitems', 'value')
)
def update_subplots(selected_column):
    df_clean = df.dropna(subset=['Monthly_Salary_Range', 'Age_Range', 'Overtime_Hours_Range', 
                                 'Remote_Work_Percentage', 'Team_Range', 'Work_Hours_Range', 
                                 'Project_Handled_Range', 'Sick_Days_Range', 'Promotion_Frequency', 
                                 selected_column])
    
    if df_clean.empty:
        fig = go.Figure()
        fig.update_layout(title="No data available")
        return fig, "Data kosong"
    
    # Gabungin semua figure ke dalam satu subplot
    fig = make_subplots(
        rows=3, cols=3,
        subplot_titles=('Monthly Salary Range', 'Age Range', 'Overtime Hours Range', 'Remote Work Percentage', 'Team Range', 'Work Hours Range', 'Project Handled Range', 'Sick Days Range', 'Promotion Frequency'),
    )
    
    x_columns = [
        ('Monthly_Salary_Range', 1, 1),
        ('Age_Range', 1, 2),
        ('Overtime_Hours_Range', 1, 3),
        ('Remote_Work_Percentage', 2, 1),
        ('Team_Range', 2, 2),
        ('Work_Hours_Range', 2, 3),
        ('Project_Handled_Range', 3, 1),
        ('Sick_Days_Range', 3, 2),
        ('Promotion_Frequency', 3, 3)
    ]
    
    colors = ['#084594', '#2171b5', '#4292c6', '#6baed6', '#9ecae1', '#c6dbef', '#deebf7']
    
    for x_col, row, col in x_columns:
        crosstab = pd.crosstab(df_clean[x_col], df_clean[selected_column])
        
        crosstab_pct = crosstab.div(crosstab.sum(axis=1), axis=0) * 100
        
        x_cats = crosstab.index.tolist()
        y_cats = crosstab.columns.tolist()
        
        for i, y_cat in enumerate(y_cats):
            y_pct = crosstab_pct[y_cat].tolist() if y_cat in crosstab_pct.columns else [0] * len(x_cats)
            
            text = [f"{val:.1f}%" if val > 0 else "" for val in y_pct]
            
            fig.add_trace(
                go.Bar(
                    x=x_cats,
                    y=y_pct,
                    name=y_cat,  
                    marker_color=colors[i % len(colors)],  
                    text=text,
                    textposition='inside', 
                    textfont=dict(size=10, color='white'), 
                    showlegend=True
                ),
                row=row, col=col
            )
    
    fig.update_layout(height=900, showlegend=True, barmode='stack', margin=dict(b=150))
    fig.for_each_xaxis(lambda x: x.update(
        showticklabels=True,
        visible=True,
        tickangle=45,  
        automargin=True,
        showline=True,
        ticks='outside'
    ))
    # Update Y-AXIS untuk persentase (0-100%)
    fig.for_each_yaxis(lambda y: y.update(
        showticklabels=True,
        visible=True,
        tickformat='.0f%', 
        showline=True,
        ticks='outside',
        range=[0, 100] 
    ))

    if selected_column == 'Performance_Score':
        keterangan1 = html.Ul([
            html.Li("As previously mentioned, monthly salaries influence and are influenced by employee performance scores. In the subplots above, it can be seen that the only factor that has a significant effect on employee performance scores is the range of monthly salaries. The highest salary range (>8000) is dominated by employees with high performance scores (5 and 4), whereas the lowest salary range (3000-3999) is dominated by employees with the lowest performance scores (1).")
        ])
    elif selected_column == 'Employee_Satisfaction_Range':
        keterangan1 = html.Ul([
            html.Li("As seen in the subplots above, there are no specific factors that have a significant influence on employee satisfaction levels, which tend to be moderate (2, 3, and 4).")
        ])
    else:
        keterangan1 = "Select a column to see the description"
        
    return fig, keterangan1

@callback(
    Output(component_id='bar-chart-resigned', component_property='figure'),
    Output(component_id='keterangan_resign', component_property='children'),
    Input(component_id='my-radio-buttons-resigned', component_property='value'),
)
def update_graph_resigned(col_chosen):
    fig_bar = px.histogram(df, x="Resigned", y=col_chosen, color=col_chosen, histfunc='count', histnorm='percent', text_auto=True, color_discrete_sequence=px.colors.sequential.Blues_r)
    fig_bar.update_layout(height=600)
    if col_chosen == 'Employee_Satisfaction_Range':
        keterangan_resign = html.Ul([
            html.Li("The percentage of employee satisfaction levels among those who chose to resign is highest at level 1, followed by level 4 and then level 2 with a slim margin."),
            html.Li("Employees with low satisfaction levels tend to find it easier to choose to resign, but high satisfaction levels do not guarantee that employees will stay."),
            html.Li("Employee satisfaction is not the only factor influencing their decision to resign."),
        ])
    elif col_chosen == 'Performance_Score':
        keterangan_resign = html.Ul([
            html.Li("The percentage of employees who chose to resign is highest among those with a performance score of 4, followed by scores of 1 and 3."),
            html.Li("When related to other variables, performance scores may influence employees' decisions to resign.")
        ])
    elif col_chosen == 'Age_Range':
        keterangan_resign = html.Ul([
            html.Li("The percentage of employees who chose to resign is highest in the age ranges >=50 and 41-50 years, with a slight difference between them."),
            html.Li("The number of employees who chose to resign is highest in the >=50 age range, and then gradually decreases as the age range decreases."),
            html.Li("Age is a factor that influences employees' decisions to resign from the company.")
        ])
    elif col_chosen == 'Monthly_Salary_Range':
        keterangan_resign = html.Ul([
            html.Li("The percentage of employees who chose to resign is highest in the salary range of 4000-4999, followed by the ranges 7000-7999 and 5000-5999 with a slight difference."),
            html.Li("Employees in both the highest and lowest monthly salary ranges have a low resignation rate.")
        ])
    elif col_chosen == 'Overtime_Hours_Range':
        keterangan_resign = html.Ul([
            html.Li("Employees who work overtime for more than 20 hours have the highest percentage in the category of those who resigned, followed by those who worked overtime for 11-20 hours and less than 10 hours."),
            html.Li("The length of overtime hours has an influence on employees' decisions to resign from the company.")
        ])
    elif col_chosen == 'Remote_Work_Frequency':
        keterangan_resign = html.Ul([
            html.Li("There is no significant comparison in the percentage of employees who decided to resign."),
            html.Li("The percentage of remote work does not have a strong correlation with employees' decision to resign.")
        ])
    elif col_chosen == 'Team_Range':
        keterangan_resign = html.Ul([
            html.Li("The number of employees who resigned and worked in teams of <= 10 people is slightly higher compared to those in teams of > 10 people."),
            html.Li("Teams with more than 10 members allow projects to be completed more easily and quickly."),
            html.Li("A larger team size can increase collaboration and support among members, which may influence employees' decision to resign.")
        ])
    elif col_chosen == 'Work_Hours_Range':
        keterangan_resign = html.Ul([
            html.Li("The highest percentage of employees who resigned is among those working 30-40 hours per week, followed by those working > 50 hours, and lastly 41-50 hours per week."),
            html.Li("Compared to team size, shorter work hours with teams of <= 10 members may allow employees more leisure time or activities outside of their main job, which can lead to main tasks being neglected and employees having to work harder to meet deadlines."),
            html.Li("Working more than 50 hours per week tends to increase the risk of resignation, as employees feel exhausted and lack time to relax."),
            html.Li("Working 41-50 hours per week is most common and does not show a significant resignation pattern.")
        ])
    elif col_chosen == 'Project_Handled_Range':
        keterangan_resign = html.Ul([
            html.Li("Although the difference is slight, employees handling 21-30 projects have the lowest resignation rate compared to others."),
            html.Li("Employees handling 31-40 projects have the highest resignation rate compared to others."),
            html.Li("The resignation rate tends to decrease as employees get older.")
        ])
    elif col_chosen == 'Years_At_Company':
        keterangan_resign = html.Ul([
            html.Li("Most employees who chose to resign are those who have worked for 10 years."),
            html.Li("When related to age distribution, the length of time an employee has been at the company may be a factor in their decision to resign.")
        ])
    elif col_chosen == 'Sick_Days_Range':
        keterangan_resign = html.Ul([
            html.Li("There is no extreme comparison between the distribution of sick days for employees who resigned and those who stayed."),
            html.Li("The length of sick days does not have a significant impact on their decision to resign.")
        ])
    elif col_chosen == 'Training_Hours_Range':
        keterangan_resign = html.Ul([
            html.Li("The percentage comparison for training hours among employees who resigned tends to be similar."),
            html.Li("When related to other variables, training hours may influence the decision to resign.")
        ])
    elif col_chosen == 'Promotions':
        keterangan_resign = html.Ul([
            html.Li("For the promotions variable, employees who resigned the most are those with 0 promotions, followed by those with 1 promotion, and lastly those with 2 promotions."),
            html.Li("Although the difference is slight, employees who did not receive any promotions have a greater chance of resigning from the company."),
            html.Li("The more promotions given, the less likely employees are to decide to resign."),
        ])
    else:
        keterangan_resign = "Select a column to see the description"
    return fig_bar, keterangan_resign

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
