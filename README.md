# 💼 TalentMagnet-AI: LinkedIn Profile & Post Creator

<div align="center">

<!-- Animated Banner -->
<img src="./github%20images/banner.svg" width="820" alt="TalentMagnet AI Banner" style="border-radius: 12px; margin-bottom: 20px; box-shadow: 0 8px 24px rgba(0,0,0,0.15);"><br>

[![Python Version](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit App](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8F7FFF?style=for-the-badge&logo=google-gemini&logoColor=white)](https://ai.google.dev/)
[![Pydantic AI](https://img.shields.io/badge/Pydantic%20AI-E23570?style=for-the-badge&logo=pydantic&logoColor=white)](https://ai.pydantic.dev/)
[![MIT License](https://img.shields.io/badge/License-MIT-05b058?style=for-the-badge)](LICENSE)

<h3>⚡ Elevate your professional brand and attract premium opportunities automatically ⚡</h3>

[🖥️ App Interface Showcase](#-app-interface-showcase) • [🎯 Key Features](#-key-features) • [🚀 Quick Start](#-quick-start) • [🏗️ System Architecture](#️-system-architecture) • [💡 Workflow](#-how-it-works) • [🔒 Security](#-security--api-safety)

---

</div>

## 📊 Project Overview

Transform your LinkedIn presence from a passive resume into an active, opportunity-attracting machine! Powered by **Google Gemini AI** and orchestrated with **Pydantic AI**, **TalentMagnet-AI** analyzes your exported LinkedIn profile PDF, highlights structural weaknesses, and crafts three optimized, high-impact posts tailored to attract hiring managers.

---

## 🖥️ App Interface Showcase

Here is a visual walkthrough of the **TalentMagnet-AI** application, demonstrating its powerful UI and workflows:

### 🌐 1. Interactive Landing Page & Setup
Get started instantly with the main workspace. Just place your `Profile.pdf` in the root directory to activate the system.

<div align="center">
  <table width="95%">
    <tr>
      <td style="background-color: #21262d; border-top-left-radius: 8px; border-top-right-radius: 8px; padding: 8px; border: 1px solid #30363d; border-bottom: none;">
        <span style="color: #ff5f56; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #ffbd2e; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #27c93f; font-size: 14px; margin-right: 15px;">●</span>
        <code style="color: #8b949e; background-color: #161b22; padding: 2px 10px; border-radius: 4px; font-size: 12px;">localhost:8501</code>
      </td>
    </tr>
    <tr>
      <td style="padding: 0; border: 1px solid #30363d; border-top: none; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px; overflow: hidden; background-color: #0d1117;">
        <img src="./github%20images/review%201.png" width="100%" style="display: block;" alt="Landing Dashboard">
      </td>
    </tr>
  </table>
</div>

<br>

### 📊 2. Deep Profile Review & Feedback
The AI reviews your skills and experience, providing actionable scores, priority guidelines, and structured feedback to instantly elevate your recruiter appeal.

<div align="center">
  <table width="95%">
    <tr>
      <td style="background-color: #21262d; border-top-left-radius: 8px; border-top-right-radius: 8px; padding: 8px; border: 1px solid #30363d; border-bottom: none;">
        <span style="color: #ff5f56; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #ffbd2e; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #27c93f; font-size: 14px; margin-right: 15px;">●</span>
        <code style="color: #8b949e; background-color: #161b22; padding: 2px 10px; border-radius: 4px; font-size: 12px;">localhost:8501/analysis</code>
      </td>
    </tr>
    <tr>
      <td style="padding: 0; border: 1px solid #30363d; border-top: none; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px; overflow: hidden; background-color: #0d1117;">
        <img src="./github%20images/analyze.png" width="100%" style="display: block;" alt="Profile Analysis Interface">
      </td>
    </tr>
  </table>
</div>

<br>

### ✍️ 3. Recruiter-Ready Content Creation
Generate professional, copy-pasteable posts designed with formatting optimizations, engaging copy, emojis, and high-impact industry hashtags.

<div align="center">
  <table width="95%">
    <tr>
      <td style="background-color: #21262d; border-top-left-radius: 8px; border-top-right-radius: 8px; padding: 8px; border: 1px solid #30363d; border-bottom: none;">
        <span style="color: #ff5f56; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #ffbd2e; font-size: 14px; margin-right: 4px;">●</span>
        <span style="color: #27c93f; font-size: 14px; margin-right: 15px;">●</span>
        <code style="color: #8b949e; background-color: #161b22; padding: 2px 10px; border-radius: 4px; font-size: 12px;">localhost:8501/creator</code>
      </td>
    </tr>
    <tr>
      <td style="padding: 0; border: 1px solid #30363d; border-top: none; border-bottom-left-radius: 8px; border-bottom-right-radius: 8px; overflow: hidden; background-color: #0d1117;">
        <img src="./github%20images/post%20create.png" width="100%" style="display: block;" alt="Post Creation Tool">
      </td>
    </tr>
  </table>
</div>

---

## 🎯 Key Features

### 📋 Deep Profile Analysis
*   **Key Strengths:** Extracts and identifies what sections make you stand out.
*   **Areas of Improvement:** Flags spelling, structure, missing details, or impact gaps.
*   **Actionable Advice:** Receives section-by-section optimizations.
*   **Top 3 Immediate Changes:** Pinpoints the highest ROI changes to make today.

### ✍️ Advanced Post Generator
*   **Post 1 (The Winner's Angle):** An achievement-focused story about a successful project or certification.
*   **Post 2 (The Expert's View):** High-value industry insights showcasing your domain depth.
*   **Post 3 (The Learner's Journey):** A professional growth narrative showing your learning path.
*   **Conversion Optimization:** Features engaging hooks, smart emoji placements, structural linebreaks, and targeted tags (`#`).

---

## 🚀 Quick Start

### ⚙️ Prerequisites
*   Python 3.9 or higher
*   Google Gemini API Key ([Get one here](https://aistudio.google.com/))
*   Your LinkedIn profile exported as a PDF file

### 📥 1. Installation & Environment setup

```bash
# 1. Clone the project repository
git clone https://github.com/yourusername/TalentMagnet-AI.git
cd TalentMagnet-AI

# 2. Set up virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# or
source .venv/bin/activate  # macOS / Linux

# 3. Install core dependencies
pip install -r requirements.txt
```

### 🗝️ 2. Configure Environment Secrets

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

### 📄 3. Place Your Profile PDF

Go to your LinkedIn profile, click **More** -> **Save to PDF**, and place that file in the root folder renamed as **`Profile.pdf`**:
```text
TalentMagnet-AI/
 ├── Profile.pdf  <-- Add this!
 ├── app.py
 └── ...
```

### 💻 4. Run the Streamlit Interface

```bash
streamlit run app.py
```

---

## 🏗️ System Architecture

```text
               ┌───────────────────────┐
               │      Profile.pdf      │
               └───────────┬───────────┘
                           │
                           ▼
               ┌───────────────────────┐
               │    PDF Parser Agent   │ (pdf_parser_Agent.py)
               └───────────┬───────────┘
                           │
                 [Parsed Profile Text]
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
 ┌───────────────────────┐   ┌───────────────────────┐
 │     Review Agent      │   │    Post Creator Agent │
 │   (review_Agent.py)   │   │   (post_Create.py)    │
 └───────────┬───────────┘   └───────────┬───────────┘
             │                           │
  [Analysis & Metrics]         [3x Recruiter Posts]
             │                           │
             └─────────────┬─────────────┘
                           ▼
               ┌───────────────────────┐
               │  Streamlit Dashboard  │ (app.py)
               └───────────────────────┘
```

---

## 💡 How It Works

1.  **Ingestion:** The system parses `Profile.pdf` using PyPDF under the hood to extract structured text.
2.  **Analysis:** The *Review Agent* maps your career trajectory, matching it against recruiter search patterns and modern industry keywords.
3.  **Generation:** The *Post Creator Agent* applies Pydantic AI constraints to generate formatted content containing the three core pillars: Achievements, Key Insights, and Personal Development.

---

## 🔒 Security & API Safety

*   **No Stored Keys:** Never hardcode your API keys. We use `.env` loading using `python-dotenv` to safeguard credentials.
*   **Privacy First:** Your resume parsing runs purely in memory on your local machine.

---

## 🤝 Contributing

We welcome additions, fixes, and improvements! 

1.  Fork the repo
2.  Create a branch: `git checkout -b feature/AmazingFeature`
3.  Commit your work: `git commit -m 'Add AmazingFeature'`
4.  Push and open a **Pull Request**

---

## 📝 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for more details.

---

<div align="center">
  <sub>Made with ❤️ for Professional Success • Powered by Gemini & Streamlit</sub>
</div>
