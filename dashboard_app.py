#Importing required packages
import streamlit as st #required for bulding interactive web pages
import pandas as pd #required for data manipulation and analysis
import plotly.express as px #required for interactive visualisation

# Loading the used dataset
@st.cache_data#helps in avoiding re-loading of CSV each time
#Read dataset and load CSV file
def load_data():
    df = pd.read_csv(r"C:\\Users\\ganes\\Downloads\\CA2\\cleaned_student_data.csv")
    return df
df = load_data()#calls function and loads data

# Main title of the dashboard
st.title("📝Student Performance Dashboard - Insights from daily habits")

#Filter section on the sidebar of the dashboard
with st.sidebar.expander("🔎Filter Options", expanded=True):
    st.markdown("### Advanced Feature: Cascading Filters")
    gender = st.selectbox("Gender", options=["All"] + sorted(df["gender"].unique().tolist()))
    age = st.selectbox("Age", options=["All"] + sorted(df["age"].unique().tolist()))
    diet = st.selectbox("Diet Quality", options=["All"] + sorted(df["diet_quality"].unique().tolist()))
    job = st.selectbox("Part-Time Job", options=["All"] + sorted(df["part_time_job"].unique().tolist()))
    study_hours = st.selectbox("Study Hours/Day", options=["All"] + sorted(df["study_hours_per_day"].unique().tolist()))
    sleep_hours = st.selectbox("Sleep Hours", options=["All"] + sorted(df["sleep_hours"].unique().tolist()))

# Applying of filters based on user selection
filtered_df = df.copy() #creating a copy of the dataframe to apply filters
#Based on user selection apply filters in the sidebar to the dashboard
if gender != "All":
    filtered_df = filtered_df[filtered_df["gender"] == gender]
if age != "All":
    filtered_df = filtered_df[filtered_df["age"] == int(age)]
if diet != "All":
    filtered_df = filtered_df[filtered_df["diet_quality"] == diet]
if job != "All":
    filtered_df = filtered_df[filtered_df["part_time_job"] == job]
if study_hours != "All":
    filtered_df = filtered_df[filtered_df["study_hours_per_day"] == float(study_hours)]
if sleep_hours != "All":
    filtered_df = filtered_df[filtered_df["sleep_hours"] == float(sleep_hours)]

#Summary Metrics
st.header("Summary Metrics")
#Creating columns for displaying key statistics
col1, col2, col3, col4, col5= st.columns(5)
st.markdown("### Advanced Feature: Connected Visualisations")
#1st metric -> average exam score
with col1:
    st.metric("Average Exam Score", f"{filtered_df['exam_score'].mean():.2f}")
#2nd metric -> average study time 
with col2:
    st.metric("Average Study Time", f"{filtered_df['study_hours_per_day'].mean():.2f}")
#3rd mertic -> average attendance percentage
with col3:
    st.metric("Average Attendance %", f"{filtered_df['attendance_percentage'].mean():.1f}%")
#4rd mertic -> average sleep hours
with col4:
    st.metric("Average Sleep Hours", f"{filtered_df['sleep_hours'].mean():.1f} hrs")
#5rd mertic -> percentage of students with part-time jobs
with col5:
    job_percent = (filtered_df["part_time_job"] == "yes").mean() * 100
    st.metric("With Part-Time Job", f"{job_percent:.1f}%")

# Visualisation of trends in the data
# Dimensions of visualisations(charts)
st.subheader("📈Trends in Exam Scores")
chart_width = 700
chart_height = 400

#creates two side by side columns
col1, col2= st.columns(2)
col3, col4= st.columns(2)
#Scatter plot for understanding exam scores VS study hours and sleep hours
with col1:
    fig1 = px.scatter(filtered_df, x="sleep_hours", y="study_hours_per_day", color="exam_score", title="Exam Score - Sleep vs Study Time", 
                      width=chart_width, height=chart_height)
    st.plotly_chart(fig1, use_container_width=True, key="fig1")

#Line plot to understand gender VS attendance percentage and exam scores
fig2 = px.line(filtered_df.sort_values("attendance_percentage"),
               x="attendance_percentage", y="exam_score", color="gender",
               title="Exam Score vs Attendance", width=chart_width, height=chart_height)
st.plotly_chart(fig2, use_container_width=True, key="fig2")

#Bar chart to understand study hour per day VS exam scores and diet quality
with col2:
    fig3 = px.bar(filtered_df, x="diet_quality", y="exam_score", color="study_hours_per_day",
              title="Diet vs Exam Score", width=chart_width, height=chart_height)
    st.plotly_chart(fig3, use_container_width=True, key="fig3")

#Histogram for exam scores VS number of students
with col3:
    fig_hist = px.histogram(filtered_df,x="exam_score",title="Distribution of Exam Scores",
        color_discrete_sequence=["#00BFC4"]  )
    fig_hist.update_layout(xaxis_title="Exam Score", yaxis_title="Number of Students",bargap=0.1)
    st.plotly_chart(fig_hist, use_container_width=True)
    
#Donut chart for exam score VS extracurricular participation
with col4:
    donut_data = filtered_df.groupby("extracurricular_participation")["exam_score"].mean().reset_index()
    fig5 = px.pie(donut_data,names="extracurricular_participation",values="exam_score",
            title="Average Exam Score   VS<br>Extracurricular Participation",hole=0.5,color_discrete_sequence=["#FFB6C1", "#87CEFA"])
    st.plotly_chart(fig5, use_container_width=True)


# Conditional checkbox to show average score by part time jobs and number of students working part-time
st.subheader("Conditional Content")
if st.checkbox("View Average Score by Part-Time Job"):
    st.subheader("Average Score by Part-Time Job")
    summary_df = filtered_df.groupby("part_time_job")["exam_score"].mean().reset_index()
    st.dataframe(summary_df)
#shows numbers of students working part time based on conditional check box 
    part_time_count = filtered_df[filtered_df["part_time_job"] == "yes"].shape[0]
    st.write(f"Number of Students Working Part-Time Jobs: **{part_time_count}**")

# Clean dataset 
st.subheader("Interactive Data Table")
st.markdown("Use filter in sidebar to refine data")
st.dataframe(filtered_df, use_container_width=True)