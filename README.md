# 🛒 ShopAgent AI

**AI Shopping Assistant with Real Gemini Tool-Use**
Built by Nakul Shriman Karthikeyan · Fintech Analyst

### 🌐 [→ LIVE DEMO](https://shopagent-ai.streamlit.app)

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://shopagent-ai.streamlit.app)

---

## 🎯 Overview

ShopAgent AI is a working AI shopping agent that uses real Google Gemini function-calling to autonomously search, compare, and purchase products on behalf of the user. End-to-end reference implementation of the agentic commerce pattern (Visa Intelligent Commerce, Shopify Sidekick, Amazon Rufus).

Try it live: https://shopagent-ai.streamlit.app

## ✨ Features

- Real Gemini Tool-Use (5 callable tools, agent autonomously selects and chains them)
- Live Action Audit Log (every tool call shown with arguments and results)
- 30-product fintech catalog (Stripe hoodie, Plaid mug, payments books, dev tools)
- 4 working promo codes with min-order rules
- Mock checkout flow (subtotal, discount, shipping, tax, mock blockchain settlement hash)
- Stripe-style UI (white and purple, sentence-case typography)

## 🛠️ The 5 Agent Tools

1. search_products(query, max_price, category)
2. get_product_details(product_id)
3. check_inventory(product_id)
4. apply_promo_code(code, subtotal)
5. execute_checkout(product_id, payment_method, promo_code)

The agent decides which tools to call and in what order. No hardcoded conversational flows.

## 🧠 Example Conversations

User: Find me a wireless mouse under $100
Agent: Calls search_products. Returns top match.

User: Buy the Patagonia R1 Pullover with code FINTECH25
Agent: Chains check_inventory then apply_promo_code then execute_checkout. Returns order confirmation with order ID.

## 🛠️ Tech Stack

Python · Streamlit · Google Gemini 2.5 Flash (function-calling) · python-dotenv

## 🚀 Run Locally

Clone the repo, install requirements, copy .env.example to .env, add your Gemini API key (free at https://aistudio.google.com/apikey), then run streamlit run app.py.

## 🌐 Why This Matters in 2026

The agentic commerce category exploded in 2025: Visa Intelligent Commerce (Oct 2025), Shopify Sidekick, Amazon Rufus, Klarna AI Shopping Assistant. McKinsey forecasts a $3 to $5 trillion agentic commerce market by 2030.

ShopAgent AI is a working reference implementation. The interesting part is the tool-use architecture: the agent makes decisions, calls tools, observes results, and synthesizes responses without hardcoded conversational flows.

## 👤 About the Builder

**Nakul Shriman Karthikeyan**
M.S. Engineering Management, Northeastern University · Fintech Analyst · IEEE Published

🔗 [LinkedIn](https://linkedin.com/in/shriman-nakul) · [Portfolio](https://nakul532.github.io)

## ⚖️ Disclaimer

Mock checkout only. No real payments, no real inventory, no real merchant integration. This project demonstrates the agentic commerce architecture, not a production shopping system. All products, brands, and prices are illustrative.
