import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import gradio as gr
import statistics
import random

# -----------------------------
# Generate Dataset for 1000 Students
# -----------------------------
def generate_dataset():
    data = []
    for student_id in range(1, 1001):
        student_name = f"Student_{student_id}"
        cgpas = np.round(
            np.clip(
                np.cumsum(np.random.normal(0.05, 0.3, 8)) + random.uniform(6, 8),
                5,
                10
            ),
            2
        )
        data.append([student_id, student_name] + cgpas.tolist())

    columns = ["Student_ID", "Student_Name"] + [f"Sem_{i}" for i in range(1, 9)]
    return pd.DataFrame(data, columns=columns)

df = generate_dataset()

# -----------------------------
# Analysis Function
# -----------------------------
def analyze_cgpa(student_id, start_sem, end_sem):

    # ---------- Validation ----------
    if student_id.strip() == "":
        return None, "❌ Please enter Student ID"

    if not student_id.isdigit():
        return None, "❌ Student ID must be a number"

    student_id = int(student_id)

    if student_id < 1 or student_id > 1000:
        return None, "❌ Student ID must be between 1 and 1000"

    if start_sem > end_sem:
        return None, "❌ Start semester cannot be greater than end semester"

    # ---------- Fetch Student Data ----------
    student_data = df[df["Student_ID"] == student_id].iloc[0]
    student_name = student_data["Student_Name"]

    semesters = list(range(start_sem, end_sem + 1))
    cgpa_values = [student_data[f"Sem_{i}"] for i in semesters]

    mean_cgpa = round(statistics.mean(cgpa_values), 2)
    std_cgpa = round(statistics.stdev(cgpa_values), 2) if len(cgpa_values) > 1 else 0

    if cgpa_values[-1] > cgpa_values[0]:
        trend = "Improving 📈"
    elif cgpa_values[-1] < cgpa_values[0]:
        trend = "Declining 📉"
    else:
        trend = "Stable ➖"

    # ---------- Plot ----------
    plt.figure()
    plt.plot(semesters, cgpa_values, marker="o")
    plt.xlabel("Semester")
    plt.ylabel("CGPA")
    plt.title(f"{student_name} (ID: {student_id}) CGPA Trend")
    plt.ylim(5, 10)
    plt.grid(True)

    return (
        plt,
        f"""
👤 **Student Name:** {student_name}  
🆔 **Student ID:** {student_id}  

📊 **CGPA Analysis**
- Selected Semesters: {start_sem} to {end_sem}
- Mean CGPA: {mean_cgpa}
- Standard Deviation: {std_cgpa}
- Performance Trend: **{trend}**
"""
    )

# -----------------------------
# Gradio UI
# -----------------------------
ui = gr.Interface(
    fn=analyze_cgpa,
    inputs=[
        gr.Textbox(
            label="Enter your Student ID",
            placeholder="Type Student ID (1 - 1000)"
        ),
        gr.Slider(1, 8, step=1, label="Start Semester"),
        gr.Slider(1, 8, step=1, label="End Semester"),
    ],
    outputs=[
        gr.Plot(label="CGPA Trend Graph"),
        gr.Markdown(label="Analysis Summary")
    ],
    title="🎓 Student CGPA Trend Analysis System",
    description="""
Analyze your CGPA trends over selected semesters. Enter your Student ID and choose the semester range to visualize your performance and get insights!
""",
)

ui.launch()
