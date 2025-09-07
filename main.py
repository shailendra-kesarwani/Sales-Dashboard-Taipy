import taipy.gui.builder as tgb
from taipy.gui import Gui
import pandas as pd
from charts_data import *
import calendar
from pathlib import Path
favicon_path = Path("images/favicon.png")

i = 2024
data = pd.read_excel("Dataset.xlsx")
month_condition=pd.Series([True]*len(data))
sale_team_condition=pd.Series([True]*len(data))
data_ = data[sale_team_condition & month_condition]

## initialize
month_index = dict((month, index) for index, month in enumerate(calendar.month_abbr) if month)
month = 'Jan'
sales_executive = 'Salah'

## compute
avg_call_fig = get_avg_calls_fig(data_, month_index)
training_level_series = data_.groupby('Training Levels')['Paid Fees'].sum().sort_values(ascending=False)
training_level_data = pd.DataFrame({'Revenue': ['{:,}'.format(v) for v in training_level_series.values], 'Training Level': training_level_series.index})
training_level_data = remove_headers(training_level_data)[:4]
polar_chart_fig = get_polar_chart(data_)

Total_Earnings = data_['Paid Fees'].sum()
sales_by_month_fig = get_sales_by_month_fig(data[sale_team_condition], month_index)
consultants_series = data_.groupby('Consultant')['Paid Fees'].sum().sort_values(ascending=False)
consultants_data = pd.DataFrame({'Sales Revenue': ['{:,}'.format(v) for v in consultants_series.values], 'Consultants': consultants_series.index})
consultants_data = remove_headers(consultants_data)[:4]
MaxSaleMonth = '{:,}'.format(data[sale_team_condition].groupby('Month')['Paid Fees'].sum().sort_values(ascending=False).values[:1][0])
MinSaleMonth = '{:,}'.format(data[sale_team_condition].groupby('Month')['Paid Fees'].sum().sort_values().values[:1][0])
AvgSaleMonth = '{:,}'.format(round(data_['Paid Fees'].mean()))
UnPaid_Calls = len(data_[data_['Paid Fees']==0])
Paid_Calls = len(data_[data_['Paid Fees']!=0])
total_paid_fig, total_unpaid_fig = get_total_paid_unpaid_piecharts(Paid_Calls, UnPaid_Calls)
EnrolledCourses = data_['Enrolled Courses'].sum()
AvgCourses = data_['Enrolled Courses'].mean()
CourseDistribution = get_course_dist(data_)
AvgPaidCallsDurationByMonth = get_avg_paid_calls_duration_bymonth(data[sale_team_condition], month_index)
AvgPaidCallsDuration = min_totime(data_['Average call duration2'].mean()*24*60)
MaxPaidCallsDuration = min_totime(data_['Average call duration2'].max()*24*60)
MinPaidCallsDuration = min_totime(data_['Average call duration2'].min()*24*60)
training_levels_fees_fig = get_training_levels_fees_fig(data)
enrolled_courses_on_training_levels_fig = get_enrolled_courses_on_training_levels_fig(data)
topSale, sales_by_team_fig = get_sales_by_team_fig(data)
topSaleConsultant, consultant_by_total_sales_fig = get_consultant_by_total_sales_fig(data)
training_models = get_training_models_fig(data)
training_model_fees_by_consultant = get_training_model_fees_by_consultant_fig(data)
training_model_fees_by_sales_team = get_training_model_fees_by_sales_team_fig(data)
advertisements_by_total_sales = get_advertisements_by_total_sales_fig(data, month_index)
multiple_donut = get_multiple_donut_fig(data)

def recompute(state):
    state.avg_call_fig = get_avg_calls_fig(state.data_, month_index)
    state.training_level_series = state.data_.groupby('Training Levels')['Paid Fees'].sum().sort_values(ascending=False)[:5]
    state.training_level_data = pd.DataFrame({'Revenue': ['{:,}'.format(v) for v in training_level_series.values], 'Training Level': training_level_series.index})
    state.training_level_data = remove_headers(state.training_level_data)[:4]
    state.consultants_series = state.data_.groupby('Consultant')['Paid Fees'].sum().sort_values(ascending=False)[:5]
    state.consultants_data = pd.DataFrame({'Sales Revenue': ['{:,}'.format(v) for v in consultants_series.values], 'Consultants': consultants_series.index})
    state.consultants_data = remove_headers(state.consultants_data)[:4]
    state.polar_chart_fig = get_polar_chart(state.data_)
    
    state.Total_Earnings = state.data_['Paid Fees'].sum()
    state.sales_by_month_fig = get_sales_by_month_fig(state.data_, month_index)
    # state.consultants_series = state.data_.groupby('Consultant')['Paid Fees'].sum().sort_values(ascending=False)
    # state.consultants_data = pd.DataFrame({'Sales Revenue': ['{:,}'.format(v) for v in consultants_series.values], 'Consultants': consultants_series.index})
    # state.consultants_data = remove_headers(consultants_data)[:4]
    state.MaxSaleMonth = '{:,}'.format(state.data_.groupby('Month')['Paid Fees'].sum().sort_values(ascending=False).values[:1][0])
    state.MinSaleMonth = '{:,}'.format(state.data_.groupby('Month')['Paid Fees'].sum().sort_values().values[:1][0])
    state.AvgSaleMonth = '{:,}'.format(round(state.data_['Paid Fees'].mean()))
    state.UnPaid_Calls = len(state.data_[state.data_['Paid Fees']==0])
    state.Paid_Calls = len(state.data_[state.data_['Paid Fees']!=0])
    state.total_paid_fig, state.total_unpaid_fig = get_total_paid_unpaid_piecharts(Paid_Calls, UnPaid_Calls)
    state.EnrolledCourses = state.data_['Enrolled Courses'].sum()
    state.AvgCourses = state.data_['Enrolled Courses'].mean()
    state.CourseDistribution = get_course_dist(state.data_)
    state.AvgPaidCallsDurationByMonth = get_avg_paid_calls_duration_bymonth(state.data_, month_index)
    state.AvgPaidCallsDuration = min_totime(state.data_['Average call duration2'].mean()*24*60)
    state.MaxPaidCallsDuration = min_totime(state.data_['Average call duration2'].max()*24*60)
    state.MinPaidCallsDuration = min_totime(state.data_['Average call duration2'].min()*24*60)
    state.training_levels_fees_fig = get_training_levels_fees_fig(state.data_)
    state.enrolled_courses_on_training_levels_fig = get_enrolled_courses_on_training_levels_fig(state.data_)
    state.topSale, state.sales_by_team_fig = get_sales_by_team_fig(state.data_)
    state.topSaleConsultant, state.consultant_by_total_sales_fig = get_consultant_by_total_sales_fig(state.data_)
    state.training_models = get_training_models_fig(state.data_)
    state.training_model_fees_by_consultant = get_training_model_fees_by_consultant_fig(state.data_)
    state.training_model_fees_by_sales_team = get_training_model_fees_by_sales_team_fig(state.data_)
    state.advertisements_by_total_sales = get_advertisements_by_total_sales_fig(state.data_, month_index)
    state.multiple_donut = get_multiple_donut_fig(state.data_)

def on_button_action(state, id, payload):
    state.month_condition=pd.Series([True]*len(data))
    state.sale_team_condition=pd.Series([True]*len(data))
    state.data_ = data[state.sale_team_condition & state.month_condition]
    # print(state.data_)
    recompute(state)

def change_month(state, var_name, var_value):
    if var_name == 'month':
        state.month_condition = pd.Series(np.where(data['Month'] == var_value, True, False))
        state.data_ = data[state.sale_team_condition & state.month_condition]
        recompute(state)

def change_salesman(state, var_name, var_value):
    if var_name == 'sales_executive':
        state.sale_team_condition = pd.Series(np.where(data['Sale Team'] == var_value, True, False))
        state.data_ = data[state.sale_team_condition & state.month_condition]
        recompute(state)

with tgb.Page() as page:
    with tgb.layout("1 2 3 6 2 2 2"):
        with tgb.part(class_name="card card-row1 align-item-top"):
            tgb.image('{"images/logo.png"}', width = "100%")#, height="100%")
            tgb.text("HighIQ's")
            tgb.text("**Sales Performance Metrics**", mode="md", class_name="my-text1")
            tgb.button("2024", on_action=on_button_action, class_name='text-grey')
            # tgb.text("2024", mode="md")
        with tgb.part(class_name="card card-row1"):
            with tgb.layout("1 4"):
                with tgb.part():
                    tgb.image('{"images/rupees.jpg"}', width='100%')
                with tgb.part():
                    tgb.text("Total Earnings", class_name='text-bold text-grey')
            # with tgb.layout("2 1"):
            #     with tgb.part():
            tgb.text("**{'{:,}'.format(Total_Earnings)}**", mode="md")
                # with tgb.part():
            tgb.text("Indian Rupees", class_name="text-small text-grey", mode="md")
            tgb.html("hr")
            with tgb.layout("3 1"):
                with tgb.part():
                    tgb.text("Total Paid Calls", class_name='text-bold text-grey text-small')
                    comparison = data['Fees Status']=='Paid'
                    Total_Paid_Calls = data[comparison & sale_team_condition & month_condition]['Paid Fees'].count()
                    tgb.text("{Total_Paid_Calls}", class_name='text-bold')
                    tgb.text("Call", class_name='text-bold text-grey text-x-small')
                with tgb.part():
                    tgb.image('{"images/headphone.png"}', height="100%", width="100%")
        with tgb.part(class_name="card card-row1 card-no_padding"):
            tgb.text("Top 5", class_name="text-xx-small")
            tgb.text("Consultants", class_name="text-bold")
            tgb.text("Sales Revenue", class_name="text-xx-small")
            tgb.table("{consultants_data}", downloadable=True, active=False, show_all=True)
        with tgb.part(class_name="card card-row1"):
            tgb.chart(figure="{sales_by_month_fig}")
            with tgb.layout("1 1 1 1 1 1"):
                with tgb.part():
                    tgb.text("Highest", class_name="text-bold")
                    tgb.text("Monthly Revenue", class_name="text-xx-small text-bold")
                    tgb.text("{MaxSaleMonth}")
                with tgb.part():
                    tgb.image('{"images/caret_up.png"}', width='20%', height='20%')
                    # tgb.text("^", class_name='text-green text-bold align-right large-font')
                with tgb.part():
                    tgb.text("Average", class_name="text-bold")
                    tgb.text("Monthly Revenue", class_name="text-xx-small text-bold")
                    tgb.text("{MinSaleMonth}")
                with tgb.part(class_name='align-item-left'):
                    tgb.image('{"images/average.webp"}', width='20%', height='20%')
                with tgb.part():
                    tgb.text("Lowest", class_name="text-bold")
                    tgb.text("Monthly Revenue", class_name="text-xx-small text-bold")
                    tgb.text("{AvgSaleMonth}")
                with tgb.part():
                    tgb.image('{"images/caret_down.png"}', width='20%', height='20%')
                    # tgb.text("v", class_name='text-red text-bold align-right large-font')
        with tgb.part(class_name="card card-row1"):
            with tgb.layout("1 1"):
                with tgb.part():
                    tgb.chart(figure="{total_paid_fig}")
                with tgb.part():
                    tgb.text("Total Paid", class_name='text-bold text-grey')
                    tgb.text("{Paid_Calls}")
                    tgb.text("call", class_name='text-bold text-grey text-x-small')
            tgb.html("hr")
            with tgb.layout("1 1"):
                with tgb.part():
                    tgb.chart(figure="{total_unpaid_fig}")
                with tgb.part():
                    tgb.text("Total UnPaid", class_name='text-bold text-grey')
                    tgb.text("{UnPaid_Calls}")
                    tgb.text("call", class_name='text-bold text-grey text-x-small')
        with tgb.part(class_name="card card-row1 card-bg align-item-top"):
            tgb.text("Monthly", class_name='white-text')
            # tgb.text("Slicer", class_name='text-xx-small white-text')
            with tgb.layout("1 1 1"):
                tgb.selector("{month}", lov="Jan;Apr;Jul;Oct", on_change=change_month)
                tgb.selector("{month}", lov="Feb;May;Aug;Nov", on_change=change_month)
                tgb.selector("{month}", lov="Mar;Jun;Sep;Dec", on_change=change_month)
        with tgb.part(class_name="card card-no_padding"):
            tgb.text("Enrolled Courses", class_name='text-bold')
            tgb.text("{EnrolledCourses}", class_name='text-purple text-bold')
            tgb.html("br")
            tgb.text("Average", class_name='text-grey text-bold')
            tgb.text("{'{:.2f}'.format(AvgCourses)} ~", class_name='text-orange')
            tgb.chart(figure="{CourseDistribution}")
    tgb.html("br")
    with tgb.layout("3 9 3 3"):
        with tgb.part():
            with tgb.part(class_name="card"):                
                tgb.text("Advertising Channel", class_name='text-bold')
                # tgb.image('{"images/spiral_chart4.png"}', width='50%', height='50%', class_name='center')
                tgb.chart(figure="{multiple_donut}")
                with tgb.layout("1 1"):
                    with tgb.part():
                        tgb.text("Youtube Channel", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='Youtube Channel'
                        Revenue_from_Youtube_Channel = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_Youtube_Channel)} M", class_name='text-grey text-bold text-small')
                        # tgb.html("br")
                        tgb.text("Google Ad", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='Google Ad'
                        Revenue_from_Google_Ad = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_Google_Ad)} M", class_name='text-grey text-bold text-small')
                        # tgb.html("br")
                        tgb.text("WhatsApp", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='WhatsApp'
                        Revenue_from_WhatsApp = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_WhatsApp)} M", class_name='text-grey text-bold text-small')
                    with tgb.part():
                        tgb.text("Company Website", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='Company Website'
                        Revenue_from_Company_Website = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_Company_Website)} M", class_name='text-grey text-bold text-small')
                        # tgb.html("br")
                        tgb.text("Facebook Page", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='Facebook Page'
                        Revenue_from_Facebook_Page = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_Facebook_Page)} M", class_name='text-grey text-bold text-small')
                        # tgb.html("br")
                        tgb.text("Television Ad", class_name='text-grey text-bold text-small')
                        comparison = data['Advertising Channel']=='Television Ad'
                        Revenue_from_Television_Ad = int(data[comparison & sale_team_condition & month_condition]['Paid Fees'].sum() / 1000000)
                        tgb.text("{'{:,}'.format(Revenue_from_Television_Ad)} M", class_name='text-grey text-bold text-small')
            tgb.html("br")
            with tgb.part(class_name="card card-no_padding"):
                with tgb.layout("2 4"):
                    with tgb.part():
                        tgb.text("Average", mode="md", class_name="my-text2 text-bold")
                        tgb.text("Calls by Month", mode="md", class_name="my-text2 text-bold")
                    with tgb.part():
                        tgb.chart(figure="{avg_call_fig}")
        with tgb.part():
            with tgb.layout("11 7"):
                with tgb.part(class_name="card card-no_padding"):
                    with tgb.layout("7 4"):
                        with tgb.part():
                            tgb.chart(figure="{AvgPaidCallsDurationByMonth}")
                        with tgb.part():
                            tgb.text("Average", class_name='text-bold')
                            tgb.text("Paid Calls Duration", class_name='text-bold')
                            tgb.text("by Months", class_name='text-bold text-grey')
                            tgb.text("{AvgPaidCallsDuration}"+" mm:ss", class_name='bg-purple large-font', width='100%')
                            tgb.image('{"images/stop_watch_timer.png"}', width = '75%')
                            with tgb.layout("1 1"):
                                with tgb.part():
                                    tgb.text('Minimum', class_name='text-bold')
                                    tgb.text('Call Duration', class_name='text-x-small text-grey')
                                    tgb.text('{MinPaidCallsDuration}')
                                    tgb.text('mm:ss', class_name='text-x-small text-grey align-center')
                                with tgb.part():
                                    tgb.text('Maximum', class_name='text-bold')
                                    tgb.text('Call Duration', class_name='text-x-small text-grey')
                                    tgb.text('{MaxPaidCallsDuration}')
                                    tgb.text('mm:ss', class_name='text-x-small text-grey align-center')
                with tgb.part(class_name="card card-no_padding"):
                    tgb.text("Top 5", class_name="text-xx-small")
                    tgb.text("Training Levels", class_name="text-bold")
                    tgb.text("Revenue", class_name="text-xx-small")
                    tgb.table("{training_level_data}", downloadable	=True, active=False, show_all=True)
            tgb.html("br")
            with tgb.layout("3 5"):
                with tgb.part():
                    with tgb.part(class_name="card card-no_padding"):
                        with tgb.layout('4 1 3'):
                            with tgb.part():
                                tgb.text("Total Sales by", class_name='text-bold text-x-small')
                                tgb.text("Sales Team", class_name='text-bold')
                            with tgb.part():
                                tgb.image('{"images/award_badge.jpg"}', width='100%')
                            with tgb.part():
                                tgb.text("{topSale[0]}", class_name='text-bold')
                                tgb.text("{'{:.1f}'.format(topSale[1]/1000000000)+'B'}", class_name='text-bold')
                                tgb.text("Top selling sales team", class_name='text-bold text-grey text-x-small')
                        tgb.chart(figure="{sales_by_team_fig}")
                with tgb.part():
                    with tgb.part(class_name="card card-no_padding"):
                        # tgb.html("br")
                        with tgb.layout('4 1 2'):
                            with tgb.part():
                                tgb.text("Consultant", class_name="text-bold")
                                tgb.text("by total sales", class_name="text-grey")
                            with tgb.part():
                                tgb.image('{"images/award_badge.jpg"}', width='50%')
                            with tgb.part():
                                tgb.text("{topSaleConsultant[0]}", class_name='text-bold')
                                tgb.text("{'{:.1f}'.format(topSaleConsultant[1]/1000000)+'M'}", class_name='text-bold')
                                tgb.text("Top selling consultant", class_name='text-bold text-grey text-x-small')
                        tgb.chart(figure="{consultant_by_total_sales_fig}")
        with tgb.part():
            with tgb.part(class_name="card"):
                with tgb.layout("3 2"):
                    with tgb.part():
                        tgb.text("Training Level's Fees", class_name='text-bold text-small')
                    with tgb.part():
                        tgb.text("by Sales Team", class_name='text-bold text-grey text-small')
                tgb.chart(figure="{training_levels_fees_fig}")
                tgb.chart(figure="{enrolled_courses_on_training_levels_fig}")
        with tgb.part():
            with tgb.part(class_name="card"):
                tgb.text("Area Code", class_name='text-bold')
                tgb.chart(figure="{polar_chart_fig}")
            tgb.html("br")
            with tgb.part(class_name="card"):
                tgb.chart(figure="{training_models}")
    tgb.html("br")
    with tgb.layout("5 2 4 6"):
        with tgb.part():
            with tgb.part(class_name="card card-row3 card-no_padding"):
                tgb.chart(figure="{training_model_fees_by_consultant}")
        with tgb.part():
            with tgb.part(class_name="card card-row3 card-bg"):
                tgb.text("Sales Team", class_name='white-text')
                # tgb.text("Slicer", class_name='text-xx-small white-text')
                tgb.selector("{sales_executive}", lov="Salah;Mohammed;Abdullah;Ahmed", on_change=change_salesman, class_name="taipy-selector")
        with tgb.part():
            with tgb.part(class_name="card card-row3"):
                tgb.chart(figure="{training_model_fees_by_sales_team}")
        with tgb.part():
            with tgb.part(class_name="card card-row3"):
                tgb.chart(figure="{advertisements_by_total_sales}")
stylekit = {
  "color_primary": "#BADA55",
  "color_secondary": "#C0FFE",
}

Gui(page=page).run(dark_mode=False, use_reloader=True, debug=True, title='Sale Dashboard', stylekit=stylekit, favicon=str(favicon_path))