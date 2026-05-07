# 🎓 Student CGPA Trend Analysis System

> A **Gradio-powered interactive web app** that generates and analyzes CGPA trends for 1,000 simulated students across 8 semesters. Enter a Student ID, pick a semester range, and instantly get a trend chart with a statistical summary.

🔗 **Live Demo:** [cgpa-trend-analysis.vercel.app](https://cgpa-trend-analysis.vercel.app)

---

## ✨ Features

- **Interactive Web UI** — Built with Gradio; no frontend code needed
- **1,000 Student Dataset** — Auto-generated on launch with realistic CGPA progressions
- **Semester Range Filter** — Select any start–end range from Semester 1 to 8
- **Trend Detection** — Automatically classifies performance as Improving 📈, Declining 📉, or Stable ➖
- **Statistical Summary** — Mean CGPA and standard deviation for the selected range
- **Input Validation** — Friendly error messages for invalid IDs or semester ranges
- **Visual Chart** — Matplotlib line plot with markers, grid, and fixed Y-axis (5–10)

---

## 🖥️ Demo

Enter a Student ID between **1 and 1000**, choose your semester range using the sliders, and the app returns:

- A **CGPA Trend Graph** (line chart)
- An **Analysis Summary** with name, mean, std deviation, and trend label

---

## ⚙️ How It Works

```
App Launch
    ↓
generate_dataset()
    → 1000 students × 8 semesters
    → CGPA values: cumulative random walk clamped to [5, 10]
    ↓
User Input (Student ID + Semester Range)
    ↓
analyze_cgpa()
    → Validate inputs
    → Fetch student row from DataFrame
    → Slice selected semesters
    → Compute mean, std deviation
    → Detect trend (first vs last CGPA)
    → Plot line chart with Matplotlib
    ↓
Output: Chart + Markdown Summary
```

### Dataset Generation Logic

Each student's CGPA is generated as a **cumulative random walk** starting from a random base between 6.0 and 8.0, with small semester-to-semester changes drawn from a normal distribution (mean=0.05, std=0.3), then clipped to the valid CGPA range [5.0, 10.0].

```python
cgpas = np.clip(
    np.cumsum(np.random.normal(0.05, 0.3, 8)) + random.uniform(6, 8),
    5, 10
)
```

### Trend Classification

| Condition | Label |
|---|---|
| Last semester CGPA > First | Improving 📈 |
| Last semester CGPA < First | Declining 📉 |
| Last semester CGPA == First | Stable ➖ |

---

## 🗂️ Project Structure

```
-CGPA-Trend-Analysis/
├── main.py            # All logic: dataset generation, analysis, Gradio UI
└── requirements.txt   # Python dependencies
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/dwivediadarsh496-commits/-CGPA-Trend-Analysis.git
cd -CGPA-Trend-Analysis

# 2. Install dependencies
pip install -r requirements.txt
```

### Run the App

```bash
python main.py
```

Gradio will launch a local server and print a URL like:

```
Running on local URL: http://127.0.0.1:7860
```

Open it in your browser to use the app. A public shareable link is also available via Gradio's built-in tunneling.

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `gradio` | Interactive web UI |
| `numpy` | Random walk CGPA generation |
| `pandas` | Student data storage and lookup |
| `matplotlib` | CGPA trend line chart |

Install all with:

```bash
pip install gradio numpy pandas matplotlib
```

---

## 📊 Sample Output

**Input:** Student ID = `42`, Start Semester = `3`, End Semester = `7`

**Chart:** Line plot of CGPA values for semesters 3 through 7

**Summary:**
```
👤 Student Name: Student_42
🆔 Student ID: 42
📊 CGPA Analysis
  - Selected Semesters: 3 to 7
  - Mean CGPA: 7.84
  - Standard Deviation: 0.31
  - Performance Trend: Improving 📈
```

---

## ✅ Input Validation

| Condition | Error Message |
|---|---|
| Empty Student ID | ❌ Please enter Student ID |
| Non-numeric ID | ❌ Student ID must be a number |
| ID outside 1–1000 | ❌ Student ID must be between 1 and 1000 |
| Start semester > End semester | ❌ Start semester cannot be greater than end semester |

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 100% |
| UI Framework | Gradio |
| Data | NumPy + Pandas (synthetic) |
| Visualization | Matplotlib |

---

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/YourFeature`)
3. Commit your changes (`git commit -m 'Add YourFeature'`)
4. Push to the branch (`git push origin feature/YourFeature`)
5. Open a Pull Request

---

## 📄 License

This project is open source. See the repository for license details.

---

*Helping students visualize their academic journey, one semester at a time. 🎓*
