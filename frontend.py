
import streamlit as st
import pandas as pd
from datetime import datetime

from integration import (
    submit_task,
    get_agent_history,
    get_agent_skills,
    get_performance
)
# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="CodeRush AI Agent",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. SESSION STATE
# ==================================================

defaults = {
    "task_history": [],
    "current_task": "",
    "last_result": None,
    "skills": [],
    "audit_logs": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==================================================
# 3. CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #101827;
    color: white;
}

h1, h2, h3 {
    color: #60A5FA;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    padding: 18px;
    border-radius: 12px;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    border: none;
    min-height: 42px;
}

.stButton button:hover {
    background-color: #1D4ED8;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# 4. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🚀 CodeRush")

st.sidebar.write("Self-Improving AI Agent Platform")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "AI Agent",
        "Dashboard",
        "Memory & Skills",
        "Task History",
        "Performance Comparison",
        "Audit Log"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Project Information")
st.sidebar.write("Member 1 - Frontend")
st.sidebar.write("Python + Streamlit")

st.sidebar.divider()

st.sidebar.caption("CodeRush | 2026")

# ==================================================
# 5. HOME PAGE
# ==================================================

if page == "Home":

    st.title("🚀 Welcome to CodeRush")

    st.subheader("Self-Improving AI Agent Platform")

    st.write(
        "An intelligent system that performs tasks, "
        "learns from experience and improves performance."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "🤖 AI AGENT\n\n"
            "Understand tasks and execute actions."
        )

    with col2:
        st.success(
            "🧠 LEARNING ENGINE\n\n"
            "Learn from previous experiences."
        )

    with col3:
        st.warning(
            "📊 PERFORMANCE\n\n"
            "Track agent improvements."
        )

    st.divider()

    st.header("Project Overview")

    st.write(
        "CodeRush is a self-improving AI agent platform. "
        "It performs tasks, evaluates results, stores "
        "experiences and improves future performance."
    )

    st.subheader("Main Features")

    features = [
        "AI-powered task execution",
        "Calculator and Python tools",
        "File processing",
        "Episodic memory",
        "Semantic memory",
        "Reflection engine",
        "Skill validation",
        "Performance monitoring",
        "Static vs Learning Agent comparison"
    ]

    for feature in features:
        st.write("✅", feature)

    if st.button("Explore AI Agent"):
        st.info("Select AI Agent from the sidebar.")

# ==================================================
# 6. AI AGENT WORKSPACE
# ==================================================

elif page == "AI Agent":

    st.title("🤖 AI Agent Workspace")

    st.write(
        "Enter a task and submit it to the CodeRush agent."
    )

    st.divider()

    task = st.text_area(
        "Enter Your Task",
        placeholder="Example: Calculate 25 multiplied by 4",
        height=120
    )

    if st.button(
        "🚀 Start AI Agent",
        use_container_width=True
    ):

        if task.strip():

            st.session_state.current_task = task

            task_record = {
                "Task": task,
                "Date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "Status": "Pending",
                "Result": "Waiting for AI engine integration"
            }

            st.session_state.task_history.append(task_record)

            st.session_state.last_result = (
                "Task received. Waiting for AI engine integration."
            )

            st.session_state.audit_logs.append({
                "Date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "Event": "New task submitted",
                "Details": task
            })

            st.success("Task submitted successfully!")

            st.subheader("⚙️ Agent Activity")

            with st.status(
                "Preparing task...",
                expanded=True
            ) as status:

                st.write("1. Receiving user task")
                st.write("2. Understanding task requirements")
                st.write("3. Preparing agent request")
                st.write("4. Waiting for AI engine")

                status.update(
                    label="Ready for AI engine integration",
                    state="complete"
                )

            st.subheader("🔧 Tool Calls")

            st.info(
                "Calculator, Python, File and API tools "
                "will be connected through Member 2."
            )

            st.subheader("✅ Final Result")

            st.write(st.session_state.last_result)

            st.subheader("🧠 Learning Information")

            st.info(
                "Memory retrieval, reflection and skill learning "
                "will be connected through Member 3."
            )

        else:

            st.error("Please enter a task first.")

    st.divider()

    st.subheader("Current Task")

    if st.session_state.current_task:
        st.write(st.session_state.current_task)
    else:
        st.info("No task submitted yet.")

elif page == "Dashboard":

    st.title("📊 CodeRush Dashboard")
    st.write("Monitor your AI agent's task performance.")

    history = st.session_state.task_history

    total_tasks = len(history)

    successful_tasks = sum(
        1 for item in history
        if item.get("response", {}).get("success") is True
    )

    pending_tasks = total_tasks - successful_tasks

    success_rate = (
        (successful_tasks / total_tasks) * 100
        if total_tasks > 0 else 0
    )

    # Statistics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tasks", total_tasks)
    col2.metric("Successful Tasks", successful_tasks)
    col3.metric("Pending Tasks", pending_tasks)
    col4.metric("Success Rate", f"{success_rate:.1f}%")

    st.markdown("---")

    # Task status chart
    st.subheader("📈 Task Status")

    if total_tasks > 0:

        chart_data = pd.DataFrame({
            "Status": ["Successful", "Pending"],
            "Number of Tasks": [
                successful_tasks,
                pending_tasks
            ]
        })

        st.bar_chart(
            chart_data.set_index("Status")
        )

        st.subheader("📋 Recent Activity")

        for item in reversed(history[-5:]):
            st.write(
                f"• {item.get('task', 'Unknown task')} — "
                f"{item.get('time', '')}"
            )

    else:
        st.info("No tasks submitted yet. Run your first task!")

    st.markdown("---")

    st.caption(
        "Statistics are based on tasks recorded in this frontend session."
    )

# ==================================================
# 8. MEMORY AND SKILLS
# ==================================================

elif page == "Memory & Skills":

    st.title("🧠 Memory & Skills")

    st.write(
        "View stored experiences and reusable skills."
    )

    st.divider()

    st.subheader("📚 Episodic Memory")

    st.info(
        "Previous task experiences will appear here "
        "after connecting the memory module."
    )

    st.divider()

    st.subheader("🎓 Semantic Memory")

    st.info(
        "Reusable lessons and knowledge will appear here."
    )

    st.divider()

    st.subheader("🛠️ Skill Library")

    if st.session_state.skills:

        skill_data = pd.DataFrame(
            st.session_state.skills
        )

        st.dataframe(
            skill_data,
            use_container_width=True
        )

    else:

        st.info("No learned skills available yet.")

# ==================================================
# 9. TASK HISTORY
# ==================================================


elif page == "Task History":

    st.title("📜 Task History")
    st.write("View, download, and manage your submitted tasks.")

    history = st.session_state.task_history

    col1, col2 = st.columns(2)

    with col1:
        if history:
            history_df = pd.DataFrame([
                {
                    "Task": item.get("task", ""),
                    "Time": item.get("time", ""),
                    "Status": (
                        "Success"
                        if item.get("response", {}).get("success")
                        else "Pending / Not Connected"
                    ),
                    "Result": item.get("response", {}).get(
                        "message", ""
                    )
                }
                for item in history
            ])

            csv_data = history_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                label="⬇️ Download History as CSV",
                data=csv_data,
                file_name="coderush_task_history.csv",
                mime="text/csv"
            )

    with col2:
        if history:
            if st.button("🗑️ Clear Task History"):
                st.session_state.task_history = []
                st.rerun()

    st.markdown("---")

    if history:
        for index, item in enumerate(reversed(history), 1):
            with st.expander(f"Task {index}"):
                st.write("**Task:**", item.get("task", ""))
                st.write("**Time:**", item.get("time", ""))

                response = item.get("response", {})

                st.write(
                    "**Status:**",
                    "Success" if response.get("success")
                    else "Pending / Not Connected"
                )

                st.write(
                    "**Response:**",
                    response.get("message", "No response")
                )
    else:
        st.info("No task history available.")

# ==================================================
# 10. PERFORMANCE COMPARISON
# ==================================================

elif page == "Performance Comparison":

    st.title("⚖️ Static vs Learning Agent")

    st.write(
        "Compare the performance of both AI agents "
        "using the same benchmark dataset."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("🤖 Static Baseline Agent")

        st.info(
            "Executes tasks without learning from "
            "previous experiences."
        )

    with col2:

        st.subheader("🧠 Learning Agent")

        st.success(
            "Uses memory, reflection and validated skills."
        )

    st.divider()

    st.subheader("📊 Benchmark Results")

    st.info(
        "Benchmark results and success-rate comparison "
        "will be connected to Member 3's benchmark module."
    )

    st.subheader("📈 Learning Curve")

    st.info(
        "Learning curve will display improvement "
        "across completed benchmark tasks."
    )

# ==================================================
# 11. AUDIT LOG
# ==================================================

elif page == "Audit Log":

    st.title("🔍 Explainability & Audit Log")

    st.write(
        "Review task submissions, learning decisions "
        "and skill validation."
    )

    st.divider()

    st.subheader("📋 Activity Records")

    if st.session_state.audit_logs:

        audit_df = pd.DataFrame(
            st.session_state.audit_logs
        )

        st.dataframe(
            audit_df,
            use_container_width=True
        )

    else:

        st.info("No activity records available.")

    st.divider()

    st.subheader("🛡️ Skill Validation")

    st.info(
        "Accepted and rejected skills will appear here."
    )

    st.subheader("🔄 Rollback History")

    st.info(
        "Skill version changes and rollback records "
        "will appear here after integration."
    )

    st.subheader("🔍 Reflection Records")

    st.info(
        "Reflection records will be provided "
        "by the learning engine."
    )

# ==================================================
# 12. FOOTER
# ==================================================

st.sidebar.divider()

st.sidebar.caption(
    "🚀 CodeRush | Self-Improving AI Agent"
)

st.sidebar.caption(
    "Laptop 1 - Member 1 | Frontend"
)
