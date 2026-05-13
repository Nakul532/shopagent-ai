# 🛍️ ShopAgent AI

**Autonomous AI Shopping Assistant · Powered by Gemini Function-Calling**
Built by Nakul Shriman Karthikeyan · Fintech Analyst

### 🌐 [**→ LIVE DEMO**](#) *(deploy URL pending)*

---

## 🎯 Overview

ShopAgent is a working simulation of the **agentic commerce economy**, where AI agents transact autonomously on behalf of users. A natural-language conversation drives a real function-calling loop: the agent searches products, checks inventory, applies promo codes, and executes checkout, all through tools.

**Try it:**
- "Find me a fintech hoodie under $60"
- "What's the best mechanical keyboard you have?"
- "Buy product P001 with promo code WELCOME10"
- "Show me everything from Stripe under $100"

The agent reasons about the request, calls the right tools in sequence, and replies in plain English. Every tool call streams to the side panel in real-time.

## ✨ Features

- **30-product catalog**: Fintech merchandise (Stripe Atlas Hoodie, Coinbase Hardware Wallet, Plaid Mug) plus tech/books/drinks
- **5 agent tools**: search_products, get_product_details, check_inventory, apply_promo_code, execute_checkout
- **Real Gemini reasoning**: Powered by Google Gemini 2.0 Flash with function-calling
- **Order management**: Tax, shipping, promo codes, payment methods
- **Confirmation guardrails**: Agent never checkouts without explicit user consent
- **Live observability**: Every tool call streams to side panel with arguments and results
- **5 payment methods**: Visa, Mastercard, Apple Pay, PayPal, USDC crypto
- **4 promo codes**: WELCOME10, FINTECH25, FOUNDER50 ($100 min), STUDENT

## 🛠 Tech Stack

Python · Streamlit · Google Gemini API (function-calling) · Pandas

## 🚀 Run Locally

```bash
git clone https://github.com/Nakul532/shopagent-ai.git
cd shopagent-ai
pip install -r requirements.txt
cp .env.example .env
# Edit .env, add your Gemini API key (free at https://aistudio.google.com/apikey)
streamlit run app.py
```

## 🧠 The Agentic Commerce Context

In 2026, AI agents are transitioning from chatbots to autonomous economic actors. Industry signals:

- **Visa Intelligent Commerce (Oct 2025)**: AI-powered commerce platform with embedded agent payments
- **Stripe Agentic Commerce Protocol**: Open spec for AI-driven checkout
- **Coinbase x402 (Apr 2025)**: HTTP-native protocol for AI agents to make stablecoin micropayments
- **Google Pay.sh + Solana (Aug 2025)**: Stablecoin-powered agentic checkout
- **McKinsey forecast**: $3-5T agentic commerce market by 2030

This project demonstrates the technical patterns this economy needs:
1. Natural-language requests → autonomous tool selection
2. Multi-step reasoning across tool calls
3. State management across conversational turns
4. Explicit user confirmation before payment
5. Real-time audit trail for compliance

## 👤 About the Builder

**Nakul Shriman Karthikeyan**
M.S. Engineering Management, Northeastern University · Fintech Analyst · IEEE Published

🔗 [LinkedIn](https://linkedin.com/in/shriman-nakul) · [Portfolio](https://nakul532.github.io)

## ⚖️ Disclaimer

All transactions are mock. No real payments occur, no real products are shipped. This project demonstrates the technical architecture of agentic commerce, not a production system.
