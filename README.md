# 🌍 India Entry Decision Engine (GCC Strategy Recommender)

A research-backed, data-driven "decision engine" designed to help global organizations evaluate their entry strategy into the Indian ecosystem. This tool analyzes company-specific inputs to provide a quantitative **'India Fit Score'** and a qualitative strategic roadmap for setting up Global Capability Centers (GCCs).

## 🚀 Overview

Global companies often struggle with the ambiguity of expanding into India. They ask: *Is now the right time? Which city fits our culture? Should we build it ourselves or outsource?* This project structures that ambiguity into a logic-based framework, converting complex business requirements into actionable consulting insights using a Python-based decision matrix.

## 🧠 How It Works

The engine operates on a 5-stage logic flow:

1.  **Input Quantization:** Maps qualitative business needs (e.g., "High" cost pressure) into numerical values (0.0 to 1.0).
2.  **Weighted Scoring:** Applies a strategic weighting model to calculate a final "India Fit Score" out of 100.
3.  **Heuristic Branching:** Uses expert rules to match industry types to specific Indian hubs (e.g., SaaS to Bengaluru, Finance to GIFT City).
4.  **Operational Modeling:** Determines the best setup model (GCC, EOR, or Outsourcing) based on control preferences and company size.
5.  **Explainability Layer:** Provides a transparent breakdown of *why* the specific recommendation was generated, ensuring the logic is "Boardroom Ready."

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Framework:** [Streamlit](https://streamlit.io/) (For the interactive Web UI)
- **Library:** Pandas (For data structuring)
- **Logic Engine:** Weighted Average Decision Matrix & Heuristic Rule Engine

## 📥 Installation & Setup

Ensure you have Python installed, then follow these steps:

1. **Clone the repository:**
   ```bash
   mkdir india-gcc-engine
   cd india-gcc-engine
