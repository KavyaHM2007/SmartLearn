import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="SmartLearn | Analytics",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# PROFESSIONAL WEBSITE THEME
# =====================================

st.markdown("""
<style>
.stApp {
    background: #F4F7FA;
    color: #202A35;
}

[data-testid="stSidebar"] {
    background: #172B3A;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3, h4 {
    color: #172B3A !important;
    font-weight: 800 !important;
}

p, label {
    color: #303C48;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #DCE5EC;
    box-shadow: 0 4px 14px rgba(25, 50, 70, 0.06);
}

[data-testid="stMetricLabel"] {
    color: #526271 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #087F8C !important;
    font-weight: 800;
}

.stButton button,
.stDownloadButton button {
    background: #087F8C;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 600;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #065F68;
    color: white !important;
}

[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
    border: 1px solid #DCE5EC;
}

hr {
    border-color: #DCE5EC;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# SAMPLE STUDENT DATA
# =====================================

data = {
    "Student": [
        "Asha", "Rahul", "Priya", "Kiran",
        "Sneha", "Arjun", "Meera", "Rohan"
    ],
    "Course": [
        "Python", "Java", "Python", "Java",
        "Python", "Java", "Python", "Java"
    ],
    "Study Hours": [5, 3, 7, 4, 6, 8, 5, 2],
    "Marks": [85, 65, 95, 70, 90, 88, 78, 55],
    "Completion": [90, 60, 100, 70, 95, 85, 80, 45],
    "Logins": [12, 8, 16, 10, 14, 15, 11, 6]
}

df = pd.DataFrame(data)


# =====================================
# SIDEBAR AND CSV UPLOAD
# =====================================

st.sidebar.title("📚 SmartLearn")
st.sidebar.caption("ONLINE LEARNING ANALYTICS")
st.sidebar.divider()

st.sidebar.subheader("📂 Upload Student Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

required_columns = [
    "Student", "Course", "Study Hours",
    "Marks", "Completion", "Logins"
]

if uploaded_file is not None:
    try:
        uploaded_df = pd.read_csv(uploaded_file)

        if all(col in uploaded_df.columns for col in required_columns):

            uploaded_df = uploaded_df[required_columns].copy()

            numeric_columns = [
                "Study Hours", "Marks",
                "Completion", "Logins"
            ]

            for col in numeric_columns:
                uploaded_df[col] = pd.to_numeric(
                    uploaded_df[col], errors="coerce"
                )

            if uploaded_df[numeric_columns].isnull().any().any():
                st.sidebar.error("Check numeric values in your CSV.")
            else:
                df = uploaded_df
                st.sidebar.success("Data uploaded successfully!")

        else:
            st.sidebar.error("Required columns are missing.")

    except Exception:
        st.sidebar.error("Unable to read this CSV file.")


# =====================================
# NAVIGATION
# =====================================

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "👨‍🎓 Students",
        "📊 Performance",
        "🎯 Course Progress"
    ]
)

st.sidebar.divider()
st.sidebar.caption("SmartLearn Analytics Platform")


# =====================================
# COMMON CHART DESIGN
# =====================================

chart_colors = [
    "#087F8C",
    "#42A5A5",
    "#75B9BE",
    "#A5D6D9"
]

def style_chart(fig):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#000000",
            size=13
        ),
        title_font=dict(
            color="#000000",
            size=19
        ),
        margin=dict(
            l=25, r=25, t=55, b=25
        ),
        hoverlabel=dict(
            bgcolor="#172B3A",
            font_color="white"
        )
    )

    fig.update_xaxes(
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000"),
        showgrid=False,
        linecolor="#000000",
        zerolinecolor="#000000"
    )

    fig.update_yaxes(
        title_font=dict(color="#000000"),
        tickfont=dict(color="#000000"),
        gridcolor="#E5E9ED",
        linecolor="#000000",
        zerolinecolor="#000000"
    )

    return fig


# =====================================
# DASHBOARD PAGE
# =====================================

if page == "🏠 Dashboard":

    st.title("📚 SmartLearn Dashboard")

    st.write(
        "Welcome to your online learning analytics platform. "
        "Monitor student performance and course progress."
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", len(df))

    col2.metric(
        "Average Marks",
        f"{df['Marks'].mean():.1f}%"
    )

    col3.metric(
        "Course Completion",
        f"{df['Completion'].mean():.1f}%"
    )

    col4.metric(
        "Average Study Hours",
        f"{df['Study Hours'].mean():.1f}"
    )

    st.divider()

    # Student marks chart

    st.subheader("📈 Student Academic Performance")

    fig = px.bar(
        df,
        x="Student",
        y="Marks",
        color="Marks",
        text="Marks",
        color_continuous_scale=[
            "#D9F0F0",
            "#42A5A5",
            "#087F8C"
        ]
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        coloraxis_showscale=False,
        yaxis_range=[0, 110]
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    # Study hours vs marks

    st.subheader("📚 Study Hours vs Academic Performance")

    fig = px.scatter(
        df,
        x="Study Hours",
        y="Marks",
        size="Logins",
        color="Course",
        hover_name="Student",
        color_discrete_sequence=[
            "#087F8C",
            "#F0A35E"
        ]
    )

    fig.update_traces(
        marker=dict(
            opacity=0.85,
            line=dict(width=1, color="white")
        )
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# STUDENTS PAGE
# =====================================

elif page == "👨‍🎓 Students":

    st.title("👨‍🎓 Student Management")

    st.write(
        "View, search and download student information."
    )

    st.divider()

    search = st.text_input(
        "🔍 Search Student",
        placeholder="Enter student name..."
    )

    if search:
        filtered = df[
            df["Student"].str.contains(
                search,
                case=False,
                na=False
            )
        ]
    else:
        filtered = df

    st.subheader("Student Records")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.write(f"Showing {len(filtered)} student record(s).")

    st.divider()

    st.subheader("📥 Download Student Report")

    csv_data = filtered.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Student Report",
        data=csv_data,
        file_name="SmartLearn_Student_Report.csv",
        mime="text/csv"
    )


# =====================================
# PERFORMANCE PAGE
# =====================================

elif page == "📊 Performance":

    st.title("📊 Academic Performance Analysis")

    st.write(
        "Understand student performance through visual analytics."
    )

    st.divider()

    st.subheader("🔍 Student Performance Insights")

    support = df[
        (df["Marks"] < 70) |
        (df["Completion"] < 60)
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Students Needing Support",
        len(support)
    )

    col2.metric(
        "Students Performing Well",
        len(df) - len(support)
    )

    if len(support) > 0:

        st.warning(
            "Some students may need additional academic support."
        )

        st.dataframe(
            support[
                ["Student", "Course", "Marks", "Completion"]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("All students are performing well!")

    st.divider()

    # Marks distribution

    st.subheader("📊 Marks Distribution")

    fig = px.histogram(
        df,
        x="Marks",
        nbins=8,
        color_discrete_sequence=["#087F8C"]
    )

    fig.update_traces(
        marker_line_color="white",
        marker_line_width=1
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    # Course distribution

    st.subheader("🥧 Course-wise Student Distribution")

    course_count = (
        df["Course"]
        .value_counts()
        .reset_index()
    )

    course_count.columns = ["Course", "Students"]

    fig = px.pie(
        course_count,
        names="Course",
        values="Students",
        hole=0.45,
        color_discrete_sequence=chart_colors
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)


# =====================================
# COURSE PROGRESS PAGE
# =====================================

elif page == "🎯 Course Progress":

    st.title("🎯 Course Progress Analysis")

    st.write(
        "Track student course completion and learning progress."
    )

    st.divider()

    # Individual completion

    st.subheader("Student Course Completion")

    fig = px.bar(
        df,
        x="Student",
        y="Completion",
        color="Completion",
        text="Completion",
        color_continuous_scale=[
            "#D9F0F0",
            "#42A5A5",
            "#087F8C"
        ]
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        coloraxis_showscale=False,
        yaxis_range=[0, 115]
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # Course-wise completion

    st.subheader("📚 Course-wise Average Completion")

    course_progress = (
        df.groupby("Course")["Completion"]
        .mean()
        .reset_index()
    )

    fig = px.bar(
        course_progress,
        x="Course",
        y="Completion",
        color="Course",
        text="Completion",
        color_discrete_sequence=chart_colors
    )

    fig.update_traces(
        texttemplate="%{text:.1f}%",
        textposition="outside"
    )

    fig.update_layout(
        showlegend=False,
        yaxis_range=[0, 115]
    )

    fig = style_chart(fig)

    st.plotly_chart(fig, use_container_width=True)

    st.success("Course progress analysis completed!")
