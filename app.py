import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="SmartLearn Dashboard",
    page_icon="📚",
    layout="wide"
)

# Sample student data
data = {
    "Student": ["Asha", "Rahul", "Priya", "Kiran", "Sneha",
                "Arjun", "Meera", "Rohan"],
    "Course": ["Python", "Java", "Python", "Java",
               "Python", "Java", "Python", "Java"],
    "Study Hours": [5, 3, 7, 4, 6, 8, 5, 2],
    "Marks": [85, 65, 95, 70, 90, 88, 78, 55],
    "Completion": [90, 60, 100, 70, 95, 85, 80, 45],
    "Logins": [12, 8, 16, 10, 14, 15, 11, 6]
}

df = pd.DataFrame(data)

# Sidebar
st.sidebar.title("📚 SmartLearn")
st.sidebar.caption("Learning Analytics Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    ["🏠 Dashboard", "👨‍🎓 Students",
     "📊 Performance", "🎯 Course Progress"]
)

st.sidebar.divider()
st.sidebar.info("Empowering smarter learning through data.")

# Dashboard
if page == "🏠 Dashboard":

    st.title("📚 SmartLearn")
    st.subheader("Online Learning Analytics Dashboard")
    st.caption("Monitor student performance, engagement and progress.")

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(df), "8 learners")
    col2.metric("Average Marks", f"{df['Marks'].mean():.1f}%")
    col3.metric("Course Completion", f"{df['Completion'].mean():.1f}%")
    col4.metric("Study Hours", f"{df['Study Hours'].mean():.1f} hrs")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("📈 Student Performance")
        fig = px.bar(
            df, x="Student", y="Marks",
            color="Marks", color_continuous_scale="viridis",
            text="Marks"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("⏰ Learning Engagement")
        fig = px.scatter(
            df, x="Study Hours", y="Marks",
            size="Logins", color="Course",
            hover_name="Student"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("🎯 Course Completion Overview")
    fig = px.bar(
        df, x="Student", y="Completion",
        color="Completion", color_continuous_scale="blues"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.success("SmartLearn is helping make learning smarter!")

# Students page
elif page == "👨‍🎓 Students":

    st.title("👨‍🎓 Student Information")
    st.write("Explore individual student learning records.")

    course = st.selectbox("Select Course", ["All"] + sorted(df["Course"].unique().tolist()))

    filtered = df if course == "All" else df[df["Course"] == course]

    st.dataframe(filtered, use_container_width=True, hide_index=True)

    st.metric("Students in selected course", len(filtered))

# Performance page
elif page == "📊 Performance":

    st.title("📊 Academic Performance Analysis")

    fig = px.histogram(
        df, x="Marks", color="Course",
        title="Distribution of Student Marks",
        nbins=8
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Top Performing Students")
    top = df.sort_values("Marks", ascending=False).head(5)
    st.dataframe(top[["Student", "Course", "Marks"]], use_container_width=True, hide_index=True)

    st.subheader("Students Who May Need Support")
    support = df[df["Marks"] < 70]
    if len(support) > 0:
        st.dataframe(support[["Student", "Marks", "Study Hours"]], use_container_width=True, hide_index=True)
    else:
        st.success("All students are performing well!")

# Course progress page
elif page == "🎯 Course Progress":

    st.title("🎯 Course Completion Analysis")

    course_summary = df.groupby("Course")["Completion"].mean().reset_index()

    fig = px.pie(
        course_summary,
        names="Course",
        values="Completion",
        hole=0.5,
        title="Average Course Completion by Course"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Individual Course Progress")

    fig = px.bar(
        df, x="Student", y="Completion",
        color="Course", barmode="group"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(df[["Student", "Course", "Completion"]], use_container_width=True, hide_index=True)