import streamlit as st
import pandas as pd
from src.analyzer import StudentPerformanceAnalyzer
from src.config import INPUT_FILE
from src.style import apply_custom_style, kpi_card

# Apply custom configuration
st.set_page_config(
    page_title="EduAnalytics Pro | Student Insights",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply CSS
apply_custom_style()

# -----------------------------
# Sidebar Navigation & Controls
# -----------------------------
with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>⚙️ Controls</h2>", unsafe_allow_html=True)
    st.divider()
    
    uploaded_file = st.file_uploader("Upload Student Data (CSV)", type=["csv"])
    use_default = st.checkbox("Use Sample Dataset", value=True)
    
    st.divider()
    st.info("💡 **Tip:** Upload your own CSV file to see customized insights immediately.")
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🛠️ Tech Stack")
    st.caption("Python • Streamlit • Plotly • Pandas")

# -----------------------------
# Header
# -----------------------------
st.markdown('<h1 class="main-title">🎓 EduAnalytics Pro</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Next-gen performance tracking & subject intelligence dashboard</p>', unsafe_allow_html=True)

# -----------------------------
# Data Loading & Processing
# -----------------------------
try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    elif use_default:
        df = pd.read_csv(INPUT_FILE)
    else:
        st.warning("Please upload a CSV file or enable the default dataset in the sidebar.")
        st.stop()

    analyzer = StudentPerformanceAnalyzer(df)
    cleaned_df = analyzer.process()

except Exception as e:
    st.error(f"❌ **Error processing data:** {e}")
    st.stop()

# -----------------------------
# KPI Section
# -----------------------------
top_student = analyzer.top_student()
best_subject, best_subject_avg = analyzer.best_subject()
weakest_subject, weakest_subject_avg = analyzer.weakest_subject()

col1, col2, col3, col4 = st.columns(4)

with col1:
    kpi_card("Total Students", f"{len(cleaned_df)}", "👥")
with col2:
    kpi_card("Class Leader", f"{top_student['Student']}", "🏆")
with col3:
    kpi_card("Top Subject", f"{best_subject}", "🌟")
with col4:
    kpi_card("Toughest Subject", f"{weakest_subject}", "📉")

# -----------------------------
# Main Tabs
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs(["📊 Performance Overview", "📈 Comparative Analysis", "🔍 Deep Dive", "📋 Raw Data"])

with tab1:
    st.markdown("### 📊 Performance Summary")
    
    col_a, col_b = st.columns([2, 1])
    
    with col_a:
        st.plotly_chart(analyzer.plot_subject_averages_plotly(), use_container_width=True)
    
    with col_b:
        st.plotly_chart(analyzer.plot_performance_distribution_plotly(), use_container_width=True)
    
    st.divider()
    
    # Insights Row
    st.markdown("### 🧠 Smart Insights")
    ins_col1, ins_col2, ins_col3 = st.columns(3)
    
    with ins_col1:
        st.info(f"**Top Achiever:** {top_student['Student']} leads the class with an impressive average of {top_student['Average']:.2f}%.")
    
    with ins_col2:
        st.success(f"**Subject Strength:** The class performs best in **{best_subject}** with an average of {best_subject_avg}%.")
    
    with ins_col3:
        st.warning(f"**Critical Area:** **{weakest_subject}** requires attention (Average: {weakest_subject_avg}%).")

with tab2:
    st.markdown("### 📈 Student Trends & Comparison")
    
    student_list = cleaned_df["Student"].unique().tolist()
    selected_students = st.multiselect(
        "Select Students to Compare:",
        options=student_list,
        default=student_list[:5] if len(student_list) >= 5 else student_list
    )
    
    if selected_students:
        st.plotly_chart(analyzer.plot_student_trends_plotly(selected_students), use_container_width=True)
    else:
        st.info("Select students from the dropdown above to visualize their performance trends.")

with tab3:
    st.markdown("### 🔍 Granular Insights & Subject Intelligence")
    
    col_c, col_d = st.columns(2)
    
    with col_c:
        st.plotly_chart(analyzer.plot_marks_heatmap_plotly(), use_container_width=True)
    
    with col_d:
        st.markdown("#### 🔗 Subject Correlation")
        st.markdown("Understanding how success in one subject relates to another.")
        # Re-using the matplotlib for correlation if plotly isn't ideal for small matrices, 
        # but let's stick to the analyzer we updated.
        fig_corr = analyzer.plot_correlation_heatmap()
        st.pyplot(fig_corr)

with tab4:
    st.markdown("### 📋 Processed Dataset")
    st.dataframe(cleaned_df, use_container_width=True)
    
    csv_data = cleaned_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇ Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_student_performance.csv",
        mime="text/csv"
    )
    
    st.markdown("### 📌 Subject-wise Statistics")
    st.table(analyzer.subject_summary())

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>EduAnalytics Pro © 2026 v1.0.0</p>", unsafe_allow_html=True)