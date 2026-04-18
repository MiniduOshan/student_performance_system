import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go


class StudentPerformanceAnalyzer:
    def __init__(self, df, logger=None, required_columns=None, subject_columns=None):
        self.df = df.copy()
        self.logger = logger
        self.required_columns = required_columns or ["Student", "Math", "Science", "English"]
        self.subject_columns = subject_columns or ["Math", "Science", "English"]

    def validate_columns(self):
        missing = [col for col in self.required_columns if col not in self.df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")

    def clean_data(self):
        self.df.columns = self.df.columns.str.strip()
        self.df["Student"] = self.df["Student"].astype(str).str.strip().str.title()

        for subject in self.subject_columns:
            self.df[subject] = pd.to_numeric(self.df[subject], errors="coerce")

        for subject in self.subject_columns:
            mean_value = self.df[subject].mean()
            self.df[subject] = self.df[subject].fillna(mean_value)

        self.df = self.df.drop_duplicates()

        for subject in self.subject_columns:
            self.df[subject] = self.df[subject].clip(lower=0, upper=100)

    def add_derived_columns(self):
        self.df["Average"] = self.df[self.subject_columns].mean(axis=1)
        self.df["Total"] = self.df[self.subject_columns].sum(axis=1)
        self.df["Max_Subject"] = self.df[self.subject_columns].idxmax(axis=1)
        self.df["Min_Subject"] = self.df[self.subject_columns].idxmin(axis=1)

        self.df["Performance_Level"] = pd.cut(
            self.df["Average"],
            bins=[0, 50, 65, 80, 100],
            labels=["Weak", "Average", "Good", "Excellent"],
            include_lowest=True
        )

    def process(self):
        self.validate_columns()
        self.clean_data()
        self.add_derived_columns()
        return self.df

    def subject_summary(self):
        summary = {}
        for subject in self.subject_columns:
            summary[subject] = {
                "Average": round(self.df[subject].mean(), 2),
                "Highest": round(self.df[subject].max(), 2),
                "Lowest": round(self.df[subject].min(), 2),
                "Std Dev": round(self.df[subject].std(), 2)
            }
        return pd.DataFrame(summary).T

    def top_student(self):
        row = self.df.loc[self.df["Average"].idxmax()]
        return row

    def weakest_student(self):
        row = self.df.loc[self.df["Average"].idxmin()]
        return row

    def best_subject(self):
        means = self.df[self.subject_columns].mean()
        return means.idxmax(), round(means.max(), 2)

    def weakest_subject(self):
        means = self.df[self.subject_columns].mean()
        return means.idxmin(), round(means.min(), 2)

    def performance_distribution(self):
        return self.df["Performance_Level"].value_counts()

    def plot_subject_averages(self):
        subject_avg = self.df[self.subject_columns].mean()
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.bar(subject_avg.index, subject_avg.values)
        ax.set_title("Subject-wise Average Marks")
        ax.set_xlabel("Subjects")
        ax.set_ylabel("Average Marks")
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        return fig

    def plot_student_trends(self, selected_students=None):
        plot_df = self.df.copy()
        if selected_students:
            plot_df = plot_df[plot_df["Student"].isin(selected_students)]

        fig, ax = plt.subplots(figsize=(10, 6))
        for _, row in plot_df.iterrows():
            ax.plot(
                self.subject_columns,
                row[self.subject_columns].values,
                marker="o",
                label=row["Student"]
            )

        ax.set_title("Student Performance Trends")
        ax.set_xlabel("Subjects")
        ax.set_ylabel("Marks")
        ax.grid(True, linestyle="--", alpha=0.4)
        ax.legend(bbox_to_anchor=(1.05, 1), loc="upper left")
        fig.tight_layout()
        return fig

    def plot_marks_heatmap(self):
        heatmap_df = self.df.set_index("Student")[self.subject_columns]
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(heatmap_df, annot=True, cmap="YlGnBu", linewidths=0.5, ax=ax)
        ax.set_title("Student Marks Heatmap")
        fig.tight_layout()
        return fig

    def plot_correlation_heatmap(self):
        corr = self.df[self.subject_columns].corr()
        fig, ax = plt.subplots(figsize=(6, 5))
        sns.heatmap(corr, annot=True, cmap="coolwarm", linewidths=0.5, ax=ax)
        ax.set_title("Subject Correlation Heatmap")
        fig.tight_layout()
        return fig

    def plot_subject_averages_plotly(self):
        subject_avg = self.df[self.subject_columns].mean().reset_index()
        subject_avg.columns = ["Subject", "Average"]
        fig = px.bar(
            subject_avg,
            x="Subject",
            y="Average",
            color="Average",
            color_continuous_scale="Blues",
            title="Subject-wise Average Marks",
            template="plotly_white"
        )
        fig.update_layout(
            showlegend=False,
            paper_bgcolor="#e9f1fa",
            plot_bgcolor="#f3f8fd",
            font=dict(color="#1f2f46")
        )
        return fig

    def plot_student_trends_plotly(self, selected_students=None):
        plot_df = self.df.copy()
        if selected_students:
            plot_df = plot_df[plot_df["Student"].isin(selected_students)]
        
        # Melt dataframe for long format plotting
        melted_df = plot_df.melt(
            id_vars=["Student"], 
            value_vars=self.subject_columns,
            var_name="Subject", 
            value_name="Marks"
        )
        
        fig = px.line(
            melted_df,
            x="Subject",
            y="Marks",
            color="Student",
            markers=True,
            title="Student Performance Trends",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set2
        )
        fig.update_layout(
            paper_bgcolor="#e9f1fa",
            plot_bgcolor="#f3f8fd",
            font=dict(color="#1f2f46")
        )
        return fig

    def plot_marks_heatmap_plotly(self):
        heatmap_df = self.df.set_index("Student")[self.subject_columns]
        fig = px.imshow(
            heatmap_df,
            labels=dict(x="Subject", y="Student", color="Marks"),
            x=self.subject_columns,
            y=self.df["Student"],
            color_continuous_scale="YlGnBu",
            title="Student Marks Heatmap",
            template="plotly_white",
            aspect="auto"
        )
        fig.update_layout(
            paper_bgcolor="#e9f1fa",
            plot_bgcolor="#f3f8fd",
            font=dict(color="#1f2f46")
        )
        return fig

    def plot_performance_distribution_plotly(self):
        dist = self.performance_distribution().reset_index()
        dist.columns = ["Level", "Count"]
        fig = px.pie(
            dist,
            values="Count",
            names="Level",
            hole=0.4,
            title="Performance Distribution",
            color_discrete_sequence=px.colors.qualitative.Pastel1,
            template="plotly_white"
        )
        fig.update_layout(
            paper_bgcolor="#e9f1fa",
            font=dict(color="#1f2f46")
        )
        return fig