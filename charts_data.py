import numpy as np
from scipy import stats
import plotly.graph_objects as go
import pandas as pd
import plotly.express as px

# data = pd.read_excel("78# Dataset.xlsx")
def apply_month_index(data, month_index):
    # data.reset_index(drop=True, inplace=True)
    data.loc[:,"iMonth"] = data["Month"].map(month_index)
    return data

def get_avg_calls_fig(data, month_index):
    data = apply_month_index(data, month_index)
    chart_data = data.groupby('iMonth')['Paid Fees'].count()
    chart_data = pd.DataFrame({'iMonth':chart_data.index, 'Calls':chart_data.values})
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=chart_data['iMonth'].tolist(), y=chart_data['Calls'].tolist(), name="spline", line_shape='spline', mode='lines', line=dict(color='red')))

    fig.update_layout(width=200, height=75, plot_bgcolor='white', margin_l=0, margin_r=0, margin_b=0, margin_t=0)
    fig.add_annotation(
        x=8, y=200,
        text=str(data['Paid Fees'].count())+" calls",
        font=dict(color="blue")
    )

    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return fig

def get_sales_by_month_fig(data, month_index):
    data = apply_month_index(data, month_index)
    chart_data = data.groupby('iMonth')['Paid Fees'].sum()
    chart_data = pd.DataFrame({'iMonth':chart_data.index, 'Earnings':chart_data.values})
    fig = px.line(chart_data, x="iMonth", y="Earnings", text="Earnings", title='<b style="color:black;font-size: 12px;">Total Earning by Months</b>')
    fig.update_traces(textposition="top center", line={'shape': 'spline', 'color':'#7019ee'}, texttemplate="%{y}")
    fig.update_layout(width=700, height=125, plot_bgcolor='white', margin_b=10, margin_t=30)
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return fig

def get_polar_chart(data):
    polar_chart_series = data.groupby('Area Code')['Paid Fees'].sum()
    polar_chart_df = pd.DataFrame({'Area Code': polar_chart_series.index, 'Paid Fees': polar_chart_series.values})
    fig = px.line_polar(polar_chart_df, r="Paid Fees", theta="Area Code", line_close=True)
    fig.update_layout(
        template=None,
        polar = dict(
            radialaxis = dict(showticklabels=False, ticks='',showline =False),
            angularaxis = dict(ticks='', showline=False, tickfont_size =8)
        ),
        width=300, height=190,
        margin_b=10, margin_t=10, margin_l=0, margin_r=0
    )
    fig.update_traces(fill="toself", line_color='#7019ee')
    return fig

def get_total_paid_unpaid_piecharts(Paid_Calls, UnPaid_Calls):
    labels = ["Paid", "UnPaid"]
    values = [Paid_Calls, UnPaid_Calls]
    palette = ['green','grey']
    fig1 = go.Figure(data = go.Pie(labels=labels, values=values, marker={'colors':palette}, hole=.85))
    percentage1 = round(Paid_Calls/(Paid_Calls+UnPaid_Calls)*100)

    fig1.update_layout(annotations=[dict(text=str(percentage1)+"%", showarrow=False, font_size=10)], margin=dict(t=10, b=10, l=10, r=10, pad=1), width=75, height=75)
    fig1.update_traces(showlegend=False, textinfo='none')
    palette = ['grey','red']
    fig2 = go.Figure(data = go.Pie(labels=labels, values=values, marker={'colors':palette}, hole=.85))
    percentage2 = round(UnPaid_Calls/(Paid_Calls+UnPaid_Calls)*100)
    fig2.update_layout(annotations=[dict(text=str(percentage2)+"%", showarrow=False, font_size=10)], margin=dict(t=10, b=10, l=10, r=10, pad=1), width=75, height=75)
    fig2.update_traces(showlegend=False, textinfo='none')

    return fig1, fig2

def remove_headers(df):
    new_header = [str(df.iloc[0].iloc[0]), df.iloc[0].iloc[1]]
    df = df[1:]
    df.columns = new_header
    return df

def get_course_dist(data):
    EnrolledCoursesChart = data.groupby('Enrolled Courses')['Enrolled Courses'].count()
    fig = px.line(EnrolledCoursesChart, x=EnrolledCoursesChart.index, y=EnrolledCoursesChart.values)
    fig.update_layout(width=150, height=80, xaxis=dict(showticklabels=False,visible=False),yaxis=dict(visible=False,showticklabels=False,),showlegend=False,plot_bgcolor="white",margin=dict(t=10,l=10,b=10,r=10))
    fig.update_traces(line_color='#800080')
    return fig

def min_totime(m):
    s = '{:02}'.format(round((m % 1) * 60))
    m = '{:02}'.format(round(m // 1))
    return m+':'+s

def get_avg_paid_calls_duration_bymonth(data, month_index):
    data = apply_month_index(data, month_index)
    monthWiseCallDuration = {}
    for i in range(len(data)):
        if data.iloc[i]['iMonth'] in monthWiseCallDuration.keys():
            monthWiseCallDuration[data.iloc[i]['iMonth']] += [data.iloc[i]['Average call duration2']] * data.iloc[i]['Number of phone calls'] 
        else:
            monthWiseCallDuration[data.iloc[i]['iMonth']] = []
    for month in monthWiseCallDuration.keys():
        monthWiseCallDuration[month] = sum(monthWiseCallDuration[month]) / len((monthWiseCallDuration[month])) * 24 * 60
    monthWiseCallDuration = {k:v for k,v in sorted(monthWiseCallDuration.items(), key=lambda kv: kv[0])}

    tickvals = [i*.75 for i in range(0,10)]
    ticktext = [min_totime(m) for m in tickvals]
    fig = go.Figure(go.Scatter(x=list(monthWiseCallDuration.keys()), y = list(monthWiseCallDuration.values()), mode='markers'), layout_yaxis_range=[0,6.5])
    fig.update_layout(width=400, height=250, showlegend=False, plot_bgcolor="white", margin=dict(t=10,l=10,b=10,r=10),
        yaxis = dict(ticktext=ticktext, tickvals= tickvals)
    )
    max_month = max(monthWiseCallDuration, key=monthWiseCallDuration.get)
    min_month = min(monthWiseCallDuration, key=monthWiseCallDuration.get)
    colors = ['#800080']*12
    colors[max_month-1] = '#FF0000'
    colors[min_month-1] = '#00ff00'
    fig.update_yaxes(nticks=10, tick0=0.25, showgrid=True, gridcolor='#D3D3D3', griddash='dot')
    fig.update_xaxes(nticks=24, title_text='Months', title_font_size=10,title_font_color='grey')
    fig.update_traces(marker=dict(color=colors, size=13))
    return fig

def get_training_levels_fees_fig(data):
    chart_data = data.groupby('Training Levels')['Paid Fees'].sum()
    fig = go.Figure(go.Bar(x=chart_data.values, y=chart_data.index, orientation='h',marker=dict(color='#7019ee')))
    annotations = [dict(y=xd, x=yd + stats.hmean(chart_data.values)/4, text="{:.1f}".format(yd/1000000000)+'B', font=dict(size=12, weight='bold'), showarrow=False) 
                for xd, yd in zip(chart_data.index.tolist(), chart_data.values.tolist())]
    fig.update_layout(width=280, height=200, plot_bgcolor="white", margin=dict(t=10,l=10,b=10,r=10), annotations = annotations, xaxis=dict(visible=False))
    fig.update_traces(width=.5)
    return fig

def get_enrolled_courses_on_training_levels_fig(data):
    chart_data = data.groupby('Training Levels')['Enrolled Courses'].sum()
    fig = px.line(chart_data, x=chart_data.index, y=chart_data.values, markers=True)
    fig.update_layout(width=275, height=230, xaxis=dict(),yaxis=dict(visible=True,showticklabels=False),plot_bgcolor="white",margin=dict(t=10,l=10,b=10,r=10))
    fig.update_traces(line_color='#7019ee')
    fig.update_xaxes(title='')
    fig.update_yaxes(showgrid=True, gridcolor='#D3D3D3', griddash='dot', title='', nticks=10, tick0=0)
    fig.update_traces(marker_color='white', marker=dict(size=12, line=dict(width=2, color='Black')))
    fig.add_annotation( x=5, y=1000, text="Enrolled Courses on Training Levels", showarrow=False, font=dict(size=12, color="red") )
    fig.update_xaxes(tickangle= -45) 
    return fig

def get_sales_by_team_fig(data):
    chart_data = data.groupby('Sale Team')['Paid Fees'].sum()
    fig = go.Figure(go.Bar(x=chart_data.values, y=chart_data.index, orientation='h',marker_color=['green','yellow','red','#7019ee']))
    annotations = [dict(y=xd, x=yd + stats.hmean(chart_data.values)/4, text="{:.1f}".format(yd/1000000000)+'B', font=dict(size=12, color='grey'), showarrow=False) 
                for xd, yd in zip(chart_data.index.tolist(), chart_data.values.tolist())]
    fig.update_layout(width=300, height=170, plot_bgcolor="white", margin=dict(t=10,l=10,b=10,r=10), annotations = annotations, xaxis=dict(visible=False), yaxis=dict(visible=False))
    fig.update_traces(width=.25)
    for idx, name in enumerate(chart_data.index.tolist()): 
        fig.add_annotation( x=0, y=idx + 0.45, text=name, xanchor='left', showarrow=False, yshift=0, font=dict(size=12, color='grey') )
    topSale = (chart_data.idxmax(), int(chart_data[chart_data.idxmax()]))
    return topSale, fig

def get_consultant_by_total_sales_fig(data):
    chart_data = data.groupby('Consultant')['Paid Fees'].sum()
    fig = go.Figure(go.Bar(y=chart_data.values, x=chart_data.index, marker_color='#7019ee'))
    annotations = [dict(textangle=-90, x=xd, y=yd + stats.hmean(chart_data.values)/2, text="{:.1f}".format(yd/1000000000)+'B', font=dict(size=12, color='#7019ee'), showarrow=False) for xd, yd in zip(chart_data.index.tolist(), chart_data.values.tolist())]
    fig.update_layout(width=550, height=170, plot_bgcolor="white", margin=dict(t=10,l=10,b=10,r=10), annotations = annotations, xaxis=dict(), yaxis=dict(visible=False))
    fig.update_traces(width=.65)
    fig.update_xaxes(tickangle= -45) 
    topSale = (chart_data.idxmax(), int(chart_data[chart_data.idxmax()]))
    return topSale, fig

def get_training_models_fig(data):
    palette = ['cyan','red','yellow','#7019ee']
    chart_data = data.groupby('Training Models')['Paid Fees'].sum()
    fig = go.Figure(data = go.Pie(labels=chart_data.index, values=[v/1000000000 for v in chart_data.values],  marker={'colors':palette},  direction='clockwise', sort=False, hole=.85))

    annotations = [dict(text="Training<br>Models", showarrow=False, font=dict(size=12, weight='bold'))]
    fig.update_layout(annotations=annotations, width=275, height=150, legend=dict(orientation="h", x=0.05, traceorder="normal"), margin=dict(t=0,l=0,b=0,r=0) )
    fig.update_traces(legendwidth=12, textinfo='value', textposition='outside', texttemplate="%{value:.1f}B")
    return fig

def get_training_model_fees_by_consultant_fig(data):
    chart_data = data.groupby(['Consultant', 'Training Models'])['Paid Fees'].sum()
    chart_data = chart_data.reset_index()
    fig = px.line(chart_data, x='Consultant', y="Paid Fees", color='Training Models')
    fig.update_layout(width=550, height=250, plot_bgcolor="white", legend=dict(orientation="h", y=-.25, x= -.1, title='<b style="color:black;">Training Models Fees</b> by Consultant'), 
        legend_title_font_color="grey", yaxis_title=None, xaxis_title=None, margin=dict(t=10,l=10,b=10,r=10))
    fig.update_yaxes(nticks=13, tick0=0, showgrid=True, gridcolor='#D3D3D3', griddash='dot')
    fig.update_xaxes(tickangle=-45)
    return fig

def get_training_model_fees_by_sales_team_fig(data):
    chart_data = data.groupby(['Sale Team', 'Training Models'])['Paid Fees'].sum()
    chart_data = chart_data.reset_index()
    fig = go.Figure(go.Bar(x=[chart_data['Sale Team'], chart_data['Training Models']], y=list(chart_data['Paid Fees']), marker_color='#7019ee'))
    fig.update_layout(width=400, height=180, plot_bgcolor="white", margin=dict(t=0,l=0,b=0,r=0), yaxis=dict(visible=False), xaxis={'showdividers':False})
    fig.update_traces(width=.3)
    fig.add_annotation(x=5, y=chart_data['Paid Fees'].max()*1.05, text='<b style="color:black;">Training Models Fees</b> by Consultant', showarrow=False, font=dict(size=12, color="grey"))
    return fig

def get_advertisements_by_total_sales_fig(data, month_index):
    data.loc[:,"iMonth"] = data["Month"].map(month_index)
    # print(data)
    index_month = {v: k for k, v in month_index.items()} 
    chart_data = data.groupby(['iMonth', 'Advertisement '])['Paid Fees'].sum()
    chart_data = chart_data.reset_index()
    fig = px.line(chart_data, x="iMonth", y="Paid Fees", color='Advertisement ')
    fig.update_layout(width=580, height=200, plot_bgcolor="white", margin=dict(t=0,l=0,b=0,r=0), yaxis_title=None, xaxis_title=None, 
        xaxis=dict(labelalias=index_month, nticks=12),
        yaxis=dict(nticks=10, showgrid=True, gridcolor='#D3D3D3', griddash='dot'),
        legend=dict(y=0.25, x= 15, title=None)
    )
    fig.add_annotation(x=2, y=chart_data['Paid Fees'].max()*1.1, text='<b style="color:black;">Advertisements</b><br>by total sales', showarrow=False, font=dict(size=12, color="grey"))
    fig.add_annotation(text='5', align='left', showarrow=False, xref='paper', yref='paper', x=1.05, y=1, bgcolor='#7019ee', font=dict(color='white', size=26))
    fig.add_annotation(text='Total<br>Advertisements', align='left', showarrow=False, xref='paper', yref='paper', x=1.285, y=1, bgcolor='#7019ee', font=dict(color='red', size=12))
    return fig

def get_multiple_donut_fig(data):
    chart_data = data.groupby('Advertising Channel')['Paid Fees'].sum()
    chart_data = chart_data.reset_index()
    chart_data.sort_values(by='Paid Fees', ascending=False, inplace=True)
    chart_data = chart_data.reset_index()
    chart_data['Cummulative Sum'] = chart_data['Paid Fees']
    for i in range(1, len(chart_data)):
        chart_data.loc[i, 'Cummulative Sum'] = chart_data.loc[i-1, 'Cummulative Sum'] + chart_data['Paid Fees'].iloc[i]
    chart_data['Rest'] = 5000000000 - chart_data['Paid Fees']

    traces = []
    colors = ['#8c7ef1', '#7317f6', '#0fe6dd', '#ffcf46', '#fa6d8d', '#00b229']
    for i in range(len(chart_data)):
        trace = go.Pie(hole=0.75, sort=False, direction='clockwise', rotation = 180, domain={'x': [0.05*i, 1-0.05*i], 'y': [0.05*i, 1-0.05*i]}, 
            values=[chart_data['Paid Fees'][i], chart_data['Rest'][i]], textinfo='none', marker={'line': {'color': 'white', 'width': 1}, 'colors': [colors[i],'#e9eaf2']})
        traces.append(trace)
    totalPaidFees = '{:.1f}'.format(chart_data['Paid Fees'].sum()/1000000000)+'B'

    annotations = [dict(text=f"Paid advertisement<br><br><b style='font-size:15;'>{totalPaidFees}</b>", showarrow=False, font=dict(size=7))]
    fig = go.Figure(data=traces)
    fig.update_layout(showlegend=False, width=180, height=180, annotations=annotations, margin=dict(t=0,l=50,b=0,r=0))
    return fig