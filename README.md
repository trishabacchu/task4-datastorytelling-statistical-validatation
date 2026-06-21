# 📊 Task 4 – Data Storytelling & Statistical Validation

> **Objective:** Transform analytical findings into a compelling business narrative and validate key insights using statistical hypothesis testing.

---

## 📖 Project Overview

This project demonstrates how data analytics can be combined with statistical validation to support business decision-making.

Instead of simply presenting charts and metrics, this project tells a complete business story by:

- Analyzing website performance before and after a redesign
- Performing statistical hypothesis testing
- Validating whether observed improvements are statistically significant
- Creating executive-ready visualizations
- Building a professional stakeholder presentation

The project simulates a real-world **A/B Testing** scenario where an organization wants to determine whether a redesigned website improves user engagement and conversion rates.

---

# 🎯 Business Problem

A company redesigned its website to improve user experience by introducing:

- Better visual hierarchy
- Improved navigation
- Faster page loading
- Optimized Call-To-Action (CTA) placement
- Responsive layout improvements

The business wants to know:

> **Did the new website layout actually improve business performance, or were the improvements caused by random chance?**

To answer this question, statistical hypothesis testing is performed.

---

# 🎯 Objectives

The project aims to:

- Build a business-focused data story
- Perform statistical validation
- Test business hypotheses
- Generate actionable recommendations
- Present findings in an executive-friendly format

---

# 📂 Project Structure

```
Task-4/
│
├── generate_data.py
├── analyze_hypothesis.py
├── generate_presentation.py
├── run_all.py
│
├── website_ab_test_data.csv
├── ab_test_key_metrics.png
├── session_duration_distribution.png
├── hypothesis_testing_summary.md
├── website_impact_presentation.pptx
│
└── README.md
```

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- python-pptx

---

# 📈 Dataset

A synthetic A/B Testing dataset was generated consisting of **1,000 visitor sessions**.

## Dataset Features

| Feature | Description |
|----------|-------------|
| visitor_id | Unique visitor identifier |
| timestamp | Visit time |
| group | Control / Treatment |
| session_duration_sec | Session duration |
| bounce | Bounce indicator |
| converted | Conversion status |

---

# 🧪 A/B Testing Setup

## Control Group

Represents the **old website layout**

Characteristics:

- Basic design
- Standard navigation
- Lower engagement
- Lower conversion rate

---

## Treatment Group

Represents the **new redesigned website**

Enhancements include:

- Improved UI
- Better CTA positioning
- Faster loading experience
- Responsive layout
- Improved visual hierarchy

---

# 📊 Business Metrics Evaluated

The following Key Performance Indicators (KPIs) were analyzed:

### ✅ Conversion Rate

Measures how many users completed the desired action.

Example:

- Registration
- Purchase
- Sign-up

---

### ✅ Session Duration

Measures how long users remain on the website.

Longer duration generally indicates:

- Better engagement
- Better content discovery
- Improved user experience

---

### ✅ Bounce Rate

Percentage of users leaving immediately without interaction.

Lower bounce rate indicates:

- Better first impression
- Improved website usability

---

# 🔬 Hypothesis Testing

## Business Hypothesis

> **The redesigned website significantly improves user conversion rates.**

---

## Null Hypothesis (H₀)

The redesigned website **does not improve** conversion rate.

```
H₀:
Conversion Rate(New Layout)
=
Conversion Rate(Old Layout)
```

---

## Alternative Hypothesis (H₁)

The redesigned website **increases** conversion rate.

```
H₁:
Conversion Rate(New Layout)
>
Conversion Rate(Old Layout)
```

---

# 📚 Statistical Tests Used

## 1. Two-Proportion Z-Test

Used for:

- Conversion Rate
- Bounce Rate

Purpose:

Determine whether differences between two proportions are statistically significant.

---

## 2. Welch's Independent T-Test

Used for:

- Session Duration

Purpose:

Compare the average engagement time between two independent groups.

---

# 📈 Statistical Validation

The analysis calculates:

- Z Statistic
- T Statistic
- p-value
- Confidence Interval (95%)
- Relative Lift
- Absolute Lift

---

# 📊 Visualizations

The project automatically generates:

### 📌 KPI Dashboard

Contains:

- Conversion Rate
- Session Duration
- Bounce Rate

Saved as:

```
ab_test_key_metrics.png
```

---

### 📌 Session Duration Distribution

Density comparison between:

- Control
- Treatment

Saved as:

```
session_duration_distribution.png
```

---

# 📑 Business Storytelling

The analytical findings are transformed into a business narrative consisting of:

## Business Objective

Why the redesign was performed.

---

## Business Challenge

Problems with the old website:

- High bounce rate
- Poor engagement
- Low conversions

---

## Key Insights

The redesign resulted in:

- Higher conversions
- Longer user sessions
- Lower bounce rate

---

## Statistical Validation

The improvements were tested using statistical methods.

Since:

```
p-value < 0.05
```

The null hypothesis is rejected.

This confirms that the observed improvements are statistically significant rather than random variation.

---

## Business Conclusion

The redesigned website creates measurable business value.

Recommended action:

✅ Deploy the redesigned website as the production version.

---

# 📽 Presentation Deck

A professional PowerPoint presentation is automatically generated.

The presentation includes:

- Business context
- Project objective
- A/B testing methodology
- Statistical validation
- Business insights
- Executive recommendations
- Final call to action

Output:

```
website_impact_presentation.pptx
```

---

# 📄 Generated Reports

The project automatically creates:

| File | Description |
|------|-------------|
| website_ab_test_data.csv | Simulated A/B testing dataset |
| ab_test_key_metrics.png | KPI comparison charts |
| session_duration_distribution.png | Distribution analysis |
| hypothesis_testing_summary.md | Complete statistical report |
| website_impact_presentation.pptx | Executive presentation |

---

# ▶️ How to Run

## Install Dependencies

```bash
pip install pandas numpy scipy matplotlib seaborn python-pptx
```

---

## Run Entire Pipeline

```bash
python run_all.py
```

The pipeline performs:

1. Generate dataset
2. Perform hypothesis testing
3. Create visualizations
4. Generate statistical report
5. Build presentation deck

---

# 📊 Workflow

```
Generate Dataset
        │
        ▼
Analyze Website Metrics
        │
        ▼
Perform Statistical Tests
        │
        ▼
Validate Business Hypothesis
        │
        ▼
Generate Visualizations
        │
        ▼
Create Business Narrative
        │
        ▼
Generate Executive Presentation
```

---

# 💼 Business Impact

This project demonstrates practical skills in:

- Data Analytics
- Business Intelligence
- A/B Testing
- Statistical Inference
- Hypothesis Testing
- Data Storytelling
- Executive Reporting
- Data Visualization
- Decision Support Systems

---

# 🎯 Learning Outcomes

Through this project, the following concepts were applied:

- Business Problem Framing
- Data Storytelling
- Statistical Thinking
- Experimental Design
- A/B Testing
- Confidence Intervals
- p-value Interpretation
- Data Visualization
- Executive Communication

---

# 🚀 Future Enhancements

Possible improvements include:

- Real-world Google Analytics integration
- Interactive Power BI Dashboard
- Tableau Dashboard
- Machine Learning-based Conversion Prediction
- Multi-Variant Testing (MVT)
- Bayesian A/B Testing
- Automated Reporting Pipeline
- Live Dashboard Deployment

---

# 👨‍💻 Author

**Tharaka Ram**

B.Tech Computer Science & Engineering

Focused on:

- Data Analytics
- Machine Learning
- Full Stack Development
- Data Science
- Business Intelligence

---

# ⭐ Acknowledgement

This project was developed as part of **Task 4 – Data Storytelling & Statistical Validation**, demonstrating how statistical analysis and business storytelling can be combined to support evidence-based decision-making in real-world business environments.
