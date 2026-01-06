# EcoPoints — Sustainable Retail Feature for Walmart

EcoPoints is a sustainability-focused feature designed for the **Walmart e-commerce platform**
to encourage eco-friendly purchasing decisions through **gamification, transparency, and smart product surfacing**.

The project was built as part of a competitive innovation challenge and was awarded **296 points**.

---

## 🌱 Problem Statement

Large-scale retail platforms face challenges such as:
- Product wastage due to near-expiry items
- Low consumer awareness of sustainability impact
- Lack of incentives for eco-conscious purchasing

EcoPoints addresses these issues by integrating sustainability directly into the shopping experience.

---

## 💡 Solution Overview

EcoPoints is implemented as an **easily pluggable functionality** within the Walmart website.

It introduces:
- A sustainability-focused shopping dashboard
- Eco-friendly product recommendations
- A **gamified rewards system** to nudge user behavior

---

## ✨ Key Features

### 🟢 Green Quotient Scoring
- Every product is assigned a **Greenness Quotient**
- Score reflects sustainability parameters such as:
  - Packaging impact
  - Shelf life
  - Waste prevention
- Higher green scores earn more EcoPoints

---

### 🕲 Near-Expiry Product Promotion
- Highlights products nearing expiry
- Encourages discounted purchase instead of wastage
- Directly contributes to sustainability goals

---

### 🎯 Gamified EcoPoints System
- Users earn points for:
  - Choosing greener products
  - Purchasing near-expiry items
- Points can be visualized on a central dashboard
- Promotes long-term eco-friendly habits

---

### 📋 Interactive Sustainability Dashboard
- Entry point via an **EcoPoints button** on the Walmart website
- Displays:
  - Product catalog
  - Sustainability indicators
  - Points earned by the user
- Clean and intuitive UI for quick decision-making

---

## 📄 Project Architecture

```
ecopoints/
├── backend/ # Business logic, scoring, APIs
├── dashboard/ # User interface for EcoPoints
├── data_prep.py # Product and sustainability data preparation
├── model_training.py # Scoring / forecasting logic (if applicable)
├── main.py # Backend server (API)
└── README.md
```

---

## 🔧 Tech Stack

### Backend
- Python
- FastAPI / Flask
- Pandas, NumPy

### Frontend / Dashboard
- Streamlit (prototype UI)
- Web-based integration-ready design

### Data & Logic
- Sustainability scoring heuristics
- Product metadata processing
- Rule-based eco-incentive system

---

## 🚀 How It Works (User Flow)

1. User clicks the **EcoPoints** button on Walmart website
2. EcoPoints dashboard opens
3. User browses products with:
   - Sustainability indicators
   - Near-expiry highlights
4. User purchases eco-friendly items
5. EcoPoints are awarded based on:
   - Greenness Quotient
   - Waste prevention impact

---

## 🎆 Outcome & Recognition

- Successfully demonstrated as a **Walmart sustainability feature**
- Awarded **296 points** in the competition
- Recognized for:
  - Practical applicability
  - Ease of integration
  - Positive sustainability impact

---

## 📋 Future Enhancements

- Integration with real Walmart inventory systems
- ML-based dynamic green scoring
- Personalized sustainability recommendations
- Real-time impact tracking (CO₂, waste reduction)

---

## 👥 Contributors

This project was developed collaboratively.

- Khushi Garg
- (Add teammate names)

---

## 📋 License

MIT License
