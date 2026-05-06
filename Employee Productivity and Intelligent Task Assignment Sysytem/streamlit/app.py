import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="Employee Dashboard", layout="wide")

# -------------------------------
# 🎨 COLORFUL PREMIUM UI CSS
# -------------------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f172a, #1e1b4b, #312e81);
    color: white;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1e293b);
}

.block-container {
    padding-top: 1.5rem;
}

.main-title {
    text-align: center;
    color: white;
    font-weight: 800;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
}

.metric-box {
    padding: 22px;
    border-radius: 18px;
    color: white;
    text-align: center;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
}

.blue { background: linear-gradient(135deg, #2563eb, #38bdf8); }
.green { background: linear-gradient(135deg, #059669, #34d399); }
.purple { background: linear-gradient(135deg, #7c3aed, #c084fc); }
.orange { background: linear-gradient(135deg, #f97316, #facc15); }
.red { background: linear-gradient(135deg, #dc2626, #fb7185); }

.glass-card {
    background: rgba(255,255,255,0.10);
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
    backdrop-filter: blur(10px);
    margin-bottom: 18px;
}

.stButton>button {
    border-radius: 25px;
    background: linear-gradient(135deg, #2563eb, #9333ea);
    color: white;
    padding: 10px 18px;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    transform: scale(1.03);
}

.stTextInput input {
    border-radius: 25px !important;
    padding: 10px !important;
}

.stSelectbox div {
    border-radius: 15px !important;
}

h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# SESSION
# -------------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.user = None
    st.session_state.selected_employee = None
    st.session_state.logs = []

# -------------------------------
# DATA
# -------------------------------
BASE_DIR = os.path.dirname(__file__)

data_path = os.path.join(BASE_DIR, "employee_productivity_100.csv")
task_path = os.path.join(BASE_DIR, "assigned_tasks.csv")

df = pd.read_csv(data_path)

if "Password" not in df.columns:
    df["Password"] = df["Name"].str.lower() + "123"
    df.to_csv(data_path, index=False)

required_task_cols = [
    "Employee_ID", "Name", "Task", "Complexity",
    "Priority", "Due_Date", "Status"
]

if not os.path.exists(task_path):
    pd.DataFrame(columns=required_task_cols).to_csv(task_path, index=False)

tasks_df_check = pd.read_csv(task_path)

for col in required_task_cols:
    if col not in tasks_df_check.columns:
        if col == "Status":
            tasks_df_check[col] = "Active"
        elif col == "Priority":
            tasks_df_check[col] = "Medium"
        elif col == "Due_Date":
            tasks_df_check[col] = ""
        else:
            tasks_df_check[col] = ""

tasks_df_check.to_csv(task_path, index=False)

# -------------------------------
# SMART RECOMMENDATION
# -------------------------------
def recommend_complexity(emp_name):
    emp = df[df["Name"] == emp_name].iloc[0]

    if emp["Productivity_Score"] >= 80 and emp["Attendance_%"] >= 80:
        return "High"
    elif emp["Productivity_Score"] >= 50 and emp["Attendance_%"] >= 60:
        return "Medium"
    else:
        return "Low"

# -------------------------------
# LOGIN
# -------------------------------
def login():

    st.markdown(
        "<h1 class='main-title'>🚀 Employee Productivity and Intelligent Task Assignment System</h1>",
        unsafe_allow_html=True
    )
    st.markdown("<p class='subtitle'>Login to continue</p>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

        st.subheader("🔐 Login")

        role = st.selectbox("Role", ["Manager", "Employee"])
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if role == "Manager" and username == "admin" and password == "admin":
                st.session_state.logged_in = True
                st.session_state.role = "Manager"
                st.session_state.logs.append("Manager logged in")
                st.rerun()

            elif role == "Employee":
                user_row = df[df["Name"] == username]

                if not user_row.empty and password == user_row.iloc[0]["Password"]:
                    st.session_state.logged_in = True
                    st.session_state.role = "Employee"
                    st.session_state.user = username
                    st.session_state.logs.append(f"{username} logged in")
                    st.rerun()
                else:
                    st.error("Invalid credentials")

        st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------
# SIDEBAR NOTIFICATIONS
# -------------------------------
def notification_panel():
    st.sidebar.divider()
    st.sidebar.subheader("🔔 Notifications")

    if len(st.session_state.logs) == 0:
        st.sidebar.info("No notifications yet")
    else:
        for log in st.session_state.logs[-5:][::-1]:
            st.sidebar.write(f"• {log}")

# -------------------------------
# MANAGER DASHBOARD
# -------------------------------
def manager():

    st.sidebar.title("📊 Manager Panel")
    page = st.sidebar.radio(
        "Navigation",
        ["Overview", "Employee Profiles", "Assign Task", "View Tasks", "Power BI Analytics"]
    )

    notification_panel()

    tasks_df = pd.read_csv(task_path)

    # ---------------- OVERVIEW ----------------
    if page == "Overview":

        st.title("🧑‍💼 Manager Dashboard")

        col1, col2, col3 = st.columns(3)

        col1.markdown(f"""
        <div class="metric-box blue">
            <h3>Total Employees</h3>
            <h1>{len(df)}</h1>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="metric-box green">
            <h3>Avg Productivity</h3>
            <h1>{round(df["Productivity_Score"].mean(), 2)}</h1>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="metric-box purple">
            <h3>Avg Attendance</h3>
            <h1>{round(df["Attendance_%"].mean(), 2)}%</h1>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        st.subheader("🏆 Leaderboard")

        top3 = df.sort_values(by="Productivity_Score", ascending=False).head(3)

        medals = ["🥇", "🥈", "🥉"]

        for idx, (_, row) in enumerate(top3.iterrows()):
            st.markdown(f"""
            <div class="glass-card">
                <h3>{medals[idx]} {row['Name']}</h3>
                <p>Productivity: {row['Productivity_Score']} | Attendance: {row['Attendance_%']}%</p>
            </div>
            """, unsafe_allow_html=True)

        st.subheader("🏆 Top 5 Performers")
        top = df.sort_values(by="Productivity_Score", ascending=False).head(5)
        st.dataframe(
            top[["Employee_ID", "Name", "Productivity_Score", "Attendance_%"]],
            use_container_width=True
        )

        st.subheader("⚠️ Employees Needing Attention")
        low = df[(df["Productivity_Score"] < 50) | (df["Attendance_%"] < 60)]

        if low.empty:
            st.success("All employees are performing well.")
        else:
            st.dataframe(
                low[["Employee_ID", "Name", "Productivity_Score", "Attendance_%"]],
                use_container_width=True
            )

    # ---------------- EMPLOYEE PROFILES ----------------
    elif page == "Employee Profiles":

        st.title("👤 Employee Profiles")

        search = st.text_input("🔍 Search Employee")

        filtered_df = df[df["Name"].str.contains(search, case=False, na=False)] if search else df

        for i, row in filtered_df.iterrows():

            st.markdown("<div class='glass-card'>", unsafe_allow_html=True)

            c1, c2, c3, c4, c5 = st.columns([2, 2, 2, 2, 2])

            c1.write(f"**👤 {row['Name']}**")
            c2.write(f"🆔 {row['Employee_ID']}")
            c3.write(f"📈 Productivity: {row['Productivity_Score']}")
            c4.write(f"📊 Attendance: {row['Attendance_%']}%")

            if c5.button("Assign Task", key=f"assign_{i}"):
                st.session_state.selected_employee = row["Name"]
                st.session_state.logs.append(f"{row['Name']} selected for task assignment")
                st.success(f"Selected {row['Name']} for task assignment")

            st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- ASSIGN TASK ----------------
    elif page == "Assign Task":

        st.title("📝 Assign Task")

        task = st.text_input("Task Name")

        names_list = list(df["Name"])
        default_emp = st.session_state.get("selected_employee")

        if default_emp not in names_list:
            default_emp = names_list[0]

        emp = st.selectbox(
            "Employee",
            names_list,
            index=names_list.index(default_emp)
        )

        recommended = recommend_complexity(emp)

        complexity = st.selectbox(
            "Complexity",
            ["Low", "Medium", "High"],
            index=["Low", "Medium", "High"].index(recommended)
        )

        priority = st.selectbox("Priority", ["Low", "Medium", "High"])
        due_date = st.date_input("Due Date", value=date.today())

        st.info(f"🧠 Recommended Complexity for {emp}: {recommended}")

        if st.button("Assign Task"):

            if task.strip() == "":
                st.warning("Enter task name")
                return

            emp_data = df[df["Name"] == emp].iloc[0]

            tasks_df.loc[
                (tasks_df["Task"] == task) &
                (tasks_df["Name"] != emp) &
                (tasks_df["Status"] == "Active"),
                "Status"
            ] = "Reassigned"

            tasks_df = tasks_df[~(
                (tasks_df["Name"] == emp) &
                (tasks_df["Status"] == "Active")
            )]

            new_row = pd.DataFrame([{
                "Employee_ID": emp_data["Employee_ID"],
                "Name": emp,
                "Task": task,
                "Complexity": complexity,
                "Priority": priority,
                "Due_Date": str(due_date),
                "Status": "Active"
            }])

            tasks_df = pd.concat([tasks_df, new_row], ignore_index=True)
            tasks_df.to_csv(task_path, index=False)

            st.session_state.selected_employee = None
            st.session_state.logs.append(f"Task '{task}' assigned to {emp}")
            st.success(f"Task assigned to {emp}")
            st.toast("Task assigned successfully 🚀")
            st.rerun()

    # ---------------- VIEW TASKS ----------------
    elif page == "View Tasks":

        st.title("📋 Assigned Tasks")

        if tasks_df.empty:
            st.info("No tasks yet")
            return

        active_count = len(tasks_df[tasks_df["Status"] == "Active"])
        completed_count = len(tasks_df[tasks_df["Status"] == "Completed"])
        reassigned_count = len(tasks_df[tasks_df["Status"] == "Reassigned"])

        col1, col2, col3 = st.columns(3)

        col1.markdown(f"""
        <div class="metric-box blue">
            <h3>Active</h3>
            <h1>{active_count}</h1>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="metric-box green">
            <h3>Completed</h3>
            <h1>{completed_count}</h1>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="metric-box orange">
            <h3>Reassigned</h3>
            <h1>{reassigned_count}</h1>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        st.download_button(
            "📥 Download Task Report CSV",
            tasks_df.to_csv(index=False),
            file_name="tasks_report.csv",
            mime="text/csv"
        )

        st.divider()

        for i, row in tasks_df.iterrows():

            c1, c2, c3, c4, c5, c6, c7 = st.columns([2, 2, 2, 2, 2, 2, 2])

            c1.write(row["Name"])
            c2.write(row["Task"])
            c3.write(row["Complexity"])
            c4.write(row["Priority"])
            c5.write(row["Due_Date"])

            if row["Status"] == "Active":
                c6.markdown("🟢 Active")
            elif row["Status"] == "Completed":
                c6.markdown("✅ Completed")
            else:
                c6.markdown("🔴 Reassigned")

            if row["Status"] == "Active":
                if c7.button("Complete", key=f"done{i}"):
                    tasks_df.at[i, "Status"] = "Completed"
                    tasks_df.to_csv(task_path, index=False)
                    st.session_state.logs.append(f"Task '{row['Task']}' completed")
                    st.rerun()
            else:
                c7.write("-")

    # ---------------- POWER BI STYLE ANALYTICS ----------------
    elif page == "Power BI Analytics":

        st.title("📊 Power BI Style Analytics Dashboard")

        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        st.subheader("🔍 Filters")

        selected_emp = st.multiselect("Filter Employees", df["Name"])
        selected_status = st.multiselect(
            "Filter Task Status",
            ["Active", "Completed", "Reassigned"]
        )
        selected_priority = st.multiselect(
            "Filter Priority",
            ["Low", "Medium", "High"]
        )

        filtered_df = df[df["Name"].isin(selected_emp)] if selected_emp else df.copy()
        filtered_tasks = tasks_df.copy()

        if selected_emp:
            filtered_tasks = filtered_tasks[filtered_tasks["Name"].isin(selected_emp)]

        if selected_status:
            filtered_tasks = filtered_tasks[filtered_tasks["Status"].isin(selected_status)]

        if selected_priority:
            filtered_tasks = filtered_tasks[filtered_tasks["Priority"].isin(selected_priority)]

        st.markdown("</div>", unsafe_allow_html=True)

        total_tasks = len(filtered_tasks)
        active_tasks = len(filtered_tasks[filtered_tasks["Status"] == "Active"]) if not filtered_tasks.empty else 0
        completed_tasks = len(filtered_tasks[filtered_tasks["Status"] == "Completed"]) if not filtered_tasks.empty else 0
        reassigned_tasks = len(filtered_tasks[filtered_tasks["Status"] == "Reassigned"]) if not filtered_tasks.empty else 0

        col1, col2, col3, col4 = st.columns(4)

        col1.markdown(f"""
        <div class="metric-box blue">
            <h4>Total Tasks</h4>
            <h1>{total_tasks}</h1>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div class="metric-box green">
            <h4>Completed</h4>
            <h1>{completed_tasks}</h1>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div class="metric-box orange">
            <h4>Active</h4>
            <h1>{active_tasks}</h1>
        </div>
        """, unsafe_allow_html=True)

        col4.markdown(f"""
        <div class="metric-box red">
            <h4>Reassigned</h4>
            <h1>{reassigned_tasks}</h1>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        left, right = st.columns(2)

        with left:
            st.subheader("📈 Productivity by Employee")
            if not filtered_df.empty:
                st.bar_chart(filtered_df.set_index("Name")[["Productivity_Score"]])
            else:
                st.info("No employee data found")

        with right:
            st.subheader("📊 Attendance by Employee")
            if not filtered_df.empty:
                st.line_chart(filtered_df.set_index("Name")[["Attendance_%"]])
            else:
                st.info("No employee data found")

        st.divider()

        left2, right2 = st.columns(2)

        with left2:
            st.subheader("🧩 Task Status Summary")
            if not filtered_tasks.empty:
                st.bar_chart(filtered_tasks["Status"].value_counts())
            else:
                st.info("No task data available")

        with right2:
            st.subheader("⚙️ Task Complexity Summary")
            if not filtered_tasks.empty:
                st.bar_chart(filtered_tasks["Complexity"].value_counts())
            else:
                st.info("No task data available")

        st.divider()

        st.subheader("🎯 Priority Summary")
        if not filtered_tasks.empty:
            st.bar_chart(filtered_tasks["Priority"].value_counts())
        else:
            st.info("No priority data available")

        st.divider()

        st.download_button(
            "📥 Download Filtered Report CSV",
            filtered_tasks.to_csv(index=False),
            file_name="filtered_tasks_report.csv",
            mime="text/csv"
        )

        st.subheader("📋 Detailed Task Report")
        if not filtered_tasks.empty:
            st.dataframe(filtered_tasks, use_container_width=True)
        else:
            st.info("No tasks assigned yet")

# -------------------------------
# EMPLOYEE DASHBOARD
# -------------------------------
def employee():

    st.sidebar.title("📊 Employee Panel")
    page = st.sidebar.radio("Navigation", ["My Tasks", "My Stats"])

    notification_panel()

    tasks_df = pd.read_csv(task_path)
    user = st.session_state.user

    emp_tasks = tasks_df[tasks_df["Name"] == user]

    if page == "My Tasks":

        st.title("📌 My Tasks")

        if emp_tasks.empty:
            st.info("No tasks assigned yet")
        else:
            active = emp_tasks[emp_tasks["Status"] == "Active"]
            completed = emp_tasks[emp_tasks["Status"] == "Completed"]
            reassigned = emp_tasks[emp_tasks["Status"] == "Reassigned"]

            col1, col2, col3 = st.columns(3)

            col1.markdown(f"""
            <div class="metric-box blue">
                <h3>Active</h3>
                <h1>{len(active)}</h1>
            </div>
            """, unsafe_allow_html=True)

            col2.markdown(f"""
            <div class="metric-box green">
                <h3>Completed</h3>
                <h1>{len(completed)}</h1>
            </div>
            """, unsafe_allow_html=True)

            col3.markdown(f"""
            <div class="metric-box orange">
                <h3>Reassigned</h3>
                <h1>{len(reassigned)}</h1>
            </div>
            """, unsafe_allow_html=True)

            st.divider()

            total_tasks = len(emp_tasks)
            completed_tasks = len(completed)

            if total_tasks > 0:
                progress = completed_tasks / total_tasks
                st.subheader("📈 Task Completion Progress")
                st.progress(progress)
                st.write(f"Progress: {round(progress * 100)}%")

            st.divider()

            st.subheader("🟢 Active Tasks")
            if active.empty:
                st.info("No active tasks")
            else:
                st.dataframe(active, use_container_width=True)

            st.subheader("✅ Completed Tasks")
            if completed.empty:
                st.info("No completed tasks")
            else:
                st.dataframe(completed, use_container_width=True)

            st.subheader("🔴 Reassigned Tasks")
            if reassigned.empty:
                st.info("No reassigned tasks")
            else:
                st.dataframe(reassigned, use_container_width=True)

    elif page == "My Stats":

        st.title("📊 My Performance")

        emp = df[df["Name"] == user]

        if not emp.empty:
            col1, col2 = st.columns(2)

            col1.markdown(f"""
            <div class="metric-box green">
                <h3>Productivity</h3>
                <h1>{emp.iloc[0]["Productivity_Score"]}</h1>
            </div>
            """, unsafe_allow_html=True)

            col2.markdown(f"""
            <div class="metric-box purple">
                <h3>Attendance</h3>
                <h1>{emp.iloc[0]["Attendance_%"]}%</h1>
            </div>
            """, unsafe_allow_html=True)

            st.divider()
            st.line_chart(emp[["Productivity_Score", "Attendance_%"]])
    

# -------------------------------
# MAIN
# -------------------------------
if not st.session_state.logged_in:
    login()
else:
    if st.session_state.role == "Manager":
        manager()
    else:
        employee()

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.session_state.user = None
        st.session_state.selected_employee = None
        st.rerun()