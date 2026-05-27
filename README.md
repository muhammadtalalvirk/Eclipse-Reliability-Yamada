# Analyzing Eclipse Bug Reports using the Yamada S-Shaped Model

This Software Quality Engineering (SQE) project applies statistical reliability engineering to open-source software development. Using historical defect tracking data from the **Eclipse dataset**, we model cumulative bug detection over time using the **Yamada Delayed S-Shaped Software Reliability Growth Model (SRGM)** to evaluate software maturity and predict remaining defects.


## 📈 Theoretical Background

The **Yamada Delayed S-Shaped Model** is a non-homogeneous Poisson process (NHPP) model. Unlike exponential models, it accounts for a learning period where software testers become familiar with the system, meaning defect detection starts slowly, accelerates, and eventually asymptotes as bugs become harder to find.

The mean value function $m(t)$ representing the cumulative number of bugs found up to time $t$ is given by:

$$m(t) = a(1 - (1 + bt)e^{-bt})$$

Where:
* **$a$**: The expected total number of defects present in the software before testing.
* **$b$**: The defect detection rate per consumer bug.
* **$t$**: Testing time intervals (weeks/months).

---

## ✨ Features
* **Data Preprocessing:** Scripts to clean raw Eclipse bug logs, grouping individual reports into cumulative periodic time-intervals.
* **Parameter Estimation:** Uses Maximum Likelihood Estimation (MLE) or Non-Linear Least Squares (NLS) to fit $a$ and $b$.
* **Predictive Metrics:** Calculates Goodness-of-Fit metrics including Mean Square Error (MSE) and the Coefficient of Determination ($R^2$).
* **Visualization Dashboard:** Generates clear graphs comparing actual vs. predicted defect curves.
