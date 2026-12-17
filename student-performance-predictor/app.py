import os
import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------
# 1. Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="Student Performance AI",
    page_icon="🎓",
    layout="wide"
)

# ----------------------------------
# 2. Backend API Configuration & Dataset
# ----------------------------------

API_BASE_URL = os.getenv("API_BASE_URL", "http://127.0.0.1:8000")

# Load student dataset for analytics pages
df = pd.read_csv("data/student_data.csv")

# ----------------------------------
# 3. Custom CSS
# ----------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    .main-title {
        font-size: 34px;
        font-weight: 750;
        color: #172554;
    }

    .subtitle {
        color: #64748B;
        font-size: 21px;
        font-weight: 650;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# 4. Sidebar Navigation
# ----------------------------------

with st.sidebar:

    st.title("🎓 Student AI")
    st.caption("Academic Intelligence Platform")

    st.divider()

    st.markdown("### Navigation")

    if st.button("🏠 Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"

    if st.button("📊 Student Analysis", use_container_width=True):
        st.session_state.page = "Student Analysis"

    if st.button("🤖 AI Prediction", use_container_width=True):
        st.session_state.page = "AI Prediction"

    if st.button("📜 Prediction History", use_container_width=True):
        st.session_state.page = "Prediction History"

    st.divider()

    st.caption("Academic Analytics & Score Prediction")

# ----------------------------------
# 5. Page Navigation & API Helper
# ----------------------------------

page = st.session_state.get("page", "Dashboard")


def fetch_predictions():
    """Fetch saved predictions from FastAPI (returns list, or None if unreachable)."""
    try:
        response = requests.get(f"{API_BASE_URL}/predictions", timeout=5)
        response.raise_for_status()
        return response.json()["predictions"]
    except requests.exceptions.RequestException:
        return None


# ----------------------------------
# 6. Student Analysis Page
# ----------------------------------

if page == "Student Analysis":

    st.title("📊 Student Analysis Dashboard")

    st.write(
        "Explore student academic performance through data analytics."
    )

    st.divider()

    # Calculate dashboard metrics
    total_students = len(df)
    average_score = df["final_score"].mean()
    average_study_hours = df["study_hours"].mean()
    average_attendance = df["attendance"].mean()

    # Display metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Students",
            total_students
        )

    with col2:
        st.metric(
            "Average Score",
            f"{average_score:.2f}"
        )

    with col3:
        st.metric(
            "Average Study Hours",
            f"{average_study_hours:.2f}"
        )

    with col4:
        st.metric(
            "Average Attendance",
            f"{average_attendance:.2f}%"
        )

    st.divider()

    st.subheader("📈 Study Hours vs Final Score")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.scatter(
        df["study_hours"],
        df["final_score"]
    )

    ax.set_xlabel("Daily Study Hours")
    ax.set_ylabel("Final Score")
    ax.set_title("Relationship Between Study Hours and Final Score")
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.subheader("📊 Attendance vs Final Score")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.scatter(
        df["attendance"],
        df["final_score"]
    )

    ax.set_xlabel("Attendance (%)")
    ax.set_ylabel("Final Score")
    ax.set_title("Relationship Between Attendance and Final Score")
    ax.grid(True)

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.subheader("📊 Final Score Distribution")

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(
        df["final_score"],
        bins=8,
        edgecolor="black"
    )

    ax.set_xlabel("Final Score")
    ax.set_ylabel("Number of Students")
    ax.set_title("Distribution of Student Final Scores")
    ax.grid(axis="y")

    st.pyplot(fig)
    plt.close(fig)

    st.divider()

    st.subheader("💡 Student Performance Insights")

    # Find highest and lowest scores
    highest_score = df["final_score"].max()
    lowest_score = df["final_score"].min()

    # Find students with high scores
    high_performers = len(
        df[df["final_score"] >= 80]
    )

    # Calculate correlations
    study_correlation = df["study_hours"].corr(df["final_score"])
    attendance_correlation = df["attendance"].corr(df["final_score"])

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            f"Highest student score: {highest_score}"
        )

        st.info(
            f"Lowest student score: {lowest_score}"
        )

    with col2:
        st.success(
            f"Students scoring 80 or above: {high_performers}"
        )

        st.info(
            f"Average score: {average_score:.2f}"
        )

    st.subheader("Feature Correlations")

    st.write(
        f"Study hours vs final score: "
        f"{study_correlation:.2f}"
    )

    st.write(
        f"Attendance vs final score: "
        f"{attendance_correlation:.2f}"
    )


# ----------------------------------
# 7. Prediction History Page
# ----------------------------------

elif page == "Prediction History":

    st.title("📜 Prediction History")

    st.write(
        "View all student performance predictions saved in the database."
    )

    st.divider()

    predictions = fetch_predictions()

    if predictions is None:

        st.warning(
            "Could not reach the backend API. "
            "Make sure FastAPI (uvicorn) is running on http://127.0.0.1:8000."
        )

    elif predictions:

        history_df = pd.DataFrame(predictions).rename(columns={
            "id": "ID",
            "student_name": "Student Name",
            "study_hours": "Study Hours",
            "attendance": "Attendance (%)",
            "previous_score": "Previous Score",
            "sleep_hours": "Sleep Hours",
            "assignment_completion": "Assignment Completion (%)",
            "predicted_score": "Predicted Score",
            "created_at": "Date"
        })

        st.subheader("Saved Predictions")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Total Predictions",
            len(history_df)
        )

        if st.button("🗑️ Clear Prediction History"):
            try:
                response = requests.delete(
                    f"{API_BASE_URL}/predictions",
                    timeout=5
                )
                response.raise_for_status()
                st.success("Prediction history cleared!")
                st.rerun()
            except requests.exceptions.RequestException as err:
                st.error(f"Failed to clear history: {err}")

    else:

        st.info(
            "No prediction history available. "
            "Make a prediction to see it here."
        )


# ----------------------------------
# 8. AI Prediction Page
# ----------------------------------

elif page == "AI Prediction":

    st.title("🤖 AI Student Performance Prediction")

    st.write(
        "Enter student details below to predict their expected final score."
    )

    st.divider()

    st.subheader("Student Information")

    # Input fields
    col1, col2 = st.columns(2)

    with col1:

        student_name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

        study_hours = st.number_input(
            "Daily Study Hours",
            min_value=0.0,
            max_value=24.0,
            value=4.0
        )

        attendance = st.number_input(
            "Attendance (%)",
            min_value=0.0,
            max_value=100.0,
            value=75.0
        )

        previous_score = st.number_input(
            "Previous Exam Score",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

    with col2:

        sleep_hours = st.number_input(
            "Daily Sleep Hours",
            min_value=0.0,
            max_value=24.0,
            value=7.0
        )

        assignment_completion = st.number_input(
            "Assignment Completion (%)",
            min_value=0.0,
            max_value=100.0,
            value=80.0
        )

    st.divider()

    if st.button(
        "🔮 Predict Student Performance",
        use_container_width=True
    ):

        if not student_name.strip():

            st.warning("Please enter the student's name.")

        else:
            payload = {
                "student_name": student_name.strip(),
                "study_hours": study_hours,
                "attendance": attendance,
                "previous_score": previous_score,
                "sleep_hours": sleep_hours,
                "assignment_completion": assignment_completion
            }

            try:
                response = requests.post(
                    f"{API_BASE_URL}/predict",
                    json=payload,
                    timeout=5
                )
                response.raise_for_status()
                result = response.json()
                predicted_score = result["predicted_score"]

                # Display result
                st.success("Prediction completed and saved to database!")

                st.subheader("Prediction Result")
                st.write(f"Student: **{result['student_name']}**")

                st.metric(
                    "Predicted Final Score",
                    f"{predicted_score:.2f} / 100"
                )

                # Visual performance indicator
                st.subheader("Performance Indicator")
                st.progress(predicted_score / 100)
                st.write(f"Predicted score: {predicted_score:.2f}%")

                st.caption(
                    "This is a model-based estimate, not a guaranteed exam result."
                )

            except requests.exceptions.RequestException as err:
                st.error(
                    "Could not reach the backend API. "
                    "Make sure FastAPI (uvicorn) is running on http://127.0.0.1:8000."
                )
                st.caption(f"Details: {err}")


# ----------------------------------
# 9. Main Dashboard Page
# ----------------------------------

else:

    st.title("🎓 Student Performance Overview")

    st.write(
        "Monitor student academic performance "
        "and identify students who may need support."
    )

    st.divider()

    # Calculate student statistics
    total_students = len(df)
    average_score = df["final_score"].mean()
    high_performers = len(df[df["final_score"] >= 80])
    students_needing_attention = len(df[df["final_score"] < 50])

    # Display key metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Students",
            total_students
        )

    with col2:
        st.metric(
            "Average Score",
            f"{average_score:.2f}"
        )

    with col3:
        st.metric(
            "High Performers",
            high_performers
        )

    with col4:
        st.metric(
            "Needs Attention",
            students_needing_attention
        )

    st.divider()

    # Student performance distribution
    st.subheader("📊 Student Performance Distribution")

    high = len(df[df["final_score"] >= 80])
    average = len(
        df[
            (df["final_score"] >= 50) &
            (df["final_score"] < 80)
        ]
    )
    low = len(df[df["final_score"] < 50])

    performance_data = pd.DataFrame({
        "Performance Category": [
            "High (80–100)",
            "Average (50–79)",
            "Needs Attention (<50)"
        ],
        "Number of Students": [
            high,
            average,
            low
        ]
    })

    st.bar_chart(
        performance_data.set_index("Performance Category")
    )

    st.divider()

    # Recent student records
    st.subheader("📋 Student Performance Records")

    st.dataframe(
        df[
            ["study_hours", "attendance",
             "previous_score", "final_score"]
        ].rename(columns={
            "study_hours": "Study Hours",
            "attendance": "Attendance (%)",
            "previous_score": "Previous Score",
            "final_score": "Final Score"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # Recent predictions from database
    st.subheader("🕒 Recent Predictions")

    recent_predictions = fetch_predictions()

    if recent_predictions is None:
        st.warning(
        "Recent predictions are temporarily unavailable. "
        "Please try again shortly."
    )
    elif recent_predictions:
        recent_df = pd.DataFrame(recent_predictions[:5]).rename(columns={
            "student_name": "Student Name",
            "predicted_score": "Predicted Score",
            "created_at": "Date"
        })
        st.dataframe(
            recent_df[["Student Name", "Predicted Score", "Date"]],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info(
            "No predictions saved yet. "
            "Go to AI Prediction to evaluate a student."
        )

    st.divider()

    # Quick navigation actions
    st.subheader("⚡ Quick Actions")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("📊 **Student Analysis**")
        st.caption("Explore academic trends and insights.")
        if st.button("Open Student Analysis", use_container_width=True):
            st.session_state.page = "Student Analysis"
            st.rerun()

    with col2:
        st.write("🤖 **AI Prediction**")
        st.caption("Estimate a student's expected score.")
        if st.button("Open AI Prediction", use_container_width=True):
            st.session_state.page = "AI Prediction"
            st.rerun()

    with col3:
        st.write("📜 **Prediction History**")
        st.caption("Review previously generated predictions.")
        if st.button("Open Prediction History", use_container_width=True):
            st.session_state.page = "Prediction History"
            st.rerun()