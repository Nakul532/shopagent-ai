"""ShopAgent AI - AI Shopping Assistant with Gemini Tool-Use"""
import streamlit as st
import os
from datetime import datetime
import google.generativeai as genai

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

from tools import PRODUCTS, PROMO_CODES, TOOL_REGISTRY, GEMINI_TOOL_DECLARATIONS

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if not GEMINI_API_KEY:
    try:
        GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        pass

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

st.set_page_config(page_title="ShopAgent AI", page_icon="🛒", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
.stApp { background-color: #F6F9FC; color: #0A2540; }
.main .block-container { padding-top: 1.5rem; max-width: 1280px; }
h1, h2, h3, h4, h5 { color: #0A2540; font-weight: 600; letter-spacing: -0.01em; }
.stMetric { background: #FFFFFF; padding: 18px 20px; border-radius: 8px; border: 1px solid #E3E8EE; }
.stMetric label { color: #525F7F !important; font-size: 11px !important; text-transform: uppercase; letter-spacing: 0.5px; font-weight: 600; }
div[data-testid="stMetricValue"] { color: #0A2540 !important; font-size: 1.6rem !important; font-weight: 600 !important; }
.stTabs [data-baseweb="tab-list"] { background: transparent; border-bottom: 1px solid #E3E8EE; gap: 4px; }
.stTabs [data-baseweb="tab"] { background: transparent; color: #525F7F; font-weight: 500; padding: 8px 16px; border-radius: 0; }
.stTabs [aria-selected="true"] { background: transparent !important; color: #635BFF !important; border-bottom: 2px solid #635BFF !important; }
.stButton > button { background: #635BFF; color: white; border: none; border-radius: 6px; padding: 8px 16px; font-weight: 500; font-size: 14px; }
.stButton > button:hover { background: #5046E5; color: white; }
.product-card { background: #FFFFFF; padding: 14px 16px; border-radius: 8px; border: 1px solid #E3E8EE; margin-bottom: 10px; }
.tool-call { background: #F0EFFE; padding: 10px 14px; border-radius: 6px; border-left: 3px solid #635BFF; margin-bottom: 8px; font-family: 'SF Mono', Monaco, monospace; font-size: 12px; color: #4B45C7; }
.order-card { background: #FFFFFF; padding: 16px 18px; border-radius: 8px; border: 1px solid #E3E8EE; margin-bottom: 12px; }
.status-pill-success { background: #E0FCEF; color: #00A341; font-size: 11px; font-weight: 600; padding: 3px 10px; border-radius: 999px; display: inline-block; }
[data-testid="stChatMessage"] { background: #FFFFFF !important; border: 1px solid #E3E8EE; border-radius: 8px; padding: 12px 16px; color: #0A2540 !important; }
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li, [data-testid="stChatMessage"] span, [data-testid="stChatMessage"] div { color: #0A2540 !important; }
[data-testid="stChatMessage"] strong { color: #0A2540 !important; font-weight: 600; }
[data-testid="stChatMessage"] em { color: #525F7F !important; }
[data-testid="stChatMessageAvatarUser"], [data-testid="stChatMessageAvatarAssistant"] { background: #F0EFFE !important; }
.footer { text-align: center; color: #8898AA; font-size: 13px; padding: 20px 0; border-top: 1px solid #E3E8EE; margin-top: 32px; }
.footer a { color: #635BFF; text-decoration: none; margin: 0 6px; }
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "tool_calls" not in st.session_state:
    st.session_state.tool_calls = []
if "orders" not in st.session_state:
    st.session_state.orders = []

st.markdown("""
<div style='background: white; padding: 20px 24px; border-radius: 10px; border: 1px solid #E3E8EE; margin-bottom: 20px; display: flex; align-items: center; justify-content: space-between;'>
<div style='display: flex; align-items: center; gap: 14px;'>
<div style='width: 42px; height: 42px; background: #635BFF; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 22px;'>🛒</div>
<div>
<div style='font-size: 18px; font-weight: 600; color: #0A2540;'>ShopAgent AI</div>
<div style='font-size: 12px; color: #525F7F;'>AI shopping assistant · Powered by Gemini function-calling</div>
</div>
</div>
<div style='display: flex; gap: 8px; align-items: center;'>
<span style='background: #E0FCEF; color: #00A341; font-size: 11px; padding: 4px 12px; border-radius: 999px; font-weight: 600;'>● Live</span>
<span style='font-size: 12px; color: #525F7F;'>Built by Nakul Shriman Karthikeyan</span>
</div>
</div>
""", unsafe_allow_html=True)

total_orders = len(st.session_state.orders)
total_revenue = sum(o["total"] for o in st.session_state.orders)
total_tools = len(st.session_state.tool_calls)
catalog_size = len(PRODUCTS)

col1, col2, col3, col4 = st.columns(4)
with col1: st.metric("Orders placed", f"{total_orders}")
with col2: st.metric("Total spent", f"${total_revenue:.2f}")
with col3: st.metric("Tool calls", f"{total_tools}")
with col4: st.metric("Catalog", f"{catalog_size} items")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat", "🧠 Agent activity", "📦 Catalog", "🧾 Orders"])


def execute_tool_call(name, args):
    fn = TOOL_REGISTRY.get(name)
    if not fn:
        return {"error": f"Unknown tool: {name}"}
    try:
        result = fn(**args)
        st.session_state.tool_calls.append({"timestamp": datetime.now().strftime("%H:%M:%S"), "name": name, "args": args, "result": result})
        if name == "execute_checkout" and result.get("status") == "completed":
            st.session_state.orders.append(result)
        return result
    except Exception as e:
        return {"error": str(e)}


with tab1:
    has_key = bool(GEMINI_API_KEY)
    if has_key:
        st.markdown("<div class='status-pill-success' style='margin-bottom: 12px;'>● Gemini agent active · 5 tools available</div>", unsafe_allow_html=True)
    else:
        st.warning("ℹ️ GEMINI_API_KEY not configured.")

    st.markdown("##### Try asking:")
    st.markdown("""
- *Find me a wireless mouse under $100*
- *What is the best book on payment systems?*
- *I need a hoodie and a coffee mug, what do you recommend?*
- *Buy the Stripe Atlas Hoodie with promo code FINTECH25*
""")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask the agent to find or buy something..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            if not has_key:
                response = "Running in mock mode. Add GEMINI_API_KEY."
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            else:
                placeholder = st.empty()
                placeholder.markdown("🤔 *Thinking...*")
                try:
                    model = genai.GenerativeModel(
                        'gemini-2.5-flash',
                        tools=[{"function_declarations": GEMINI_TOOL_DECLARATIONS}],
                        system_instruction="You are ShopAgent, a helpful AI shopping assistant. Use search_products to find items. Use get_product_details for specifics. Check inventory before recommending purchases. Use apply_promo_code if discount mentioned. Use execute_checkout only when user confirms. Be conversational and concise."
                    )
                    chat = model.start_chat(enable_automatic_function_calling=False)
                    response = chat.send_message(prompt)
                    final_text = ""
                    iterations = 0
                    while iterations < 5:
                        # Always try to extract any text first (even alongside tool calls)
                        for part in response.parts:
                            if hasattr(part, 'text') and part.text:
                                final_text += part.text
                        function_calls = [part.function_call for part in response.parts if part.function_call]
                        if not function_calls:
                            break
                        function_responses = []
                        for fc in function_calls:
                            tool_name = fc.name
                            tool_args = dict(fc.args) if fc.args else {}
                            placeholder.markdown(f"🔧 *Calling `{tool_name}`...*")
                            tool_result = execute_tool_call(tool_name, tool_args)
                            function_responses.append({"function_response": {"name": tool_name, "response": {"result": tool_result}}})
                        response = chat.send_message(function_responses)
                        iterations += 1
                    # Final pass after loop in case last response has text
                    if iterations >= 5 or not final_text:
                        for part in response.parts:
                            if hasattr(part, 'text') and part.text:
                                final_text += part.text
                    if not final_text.strip():
                        final_text = "I have completed the requested action. Let me know if you need anything else."
                    placeholder.markdown(final_text)
                    st.session_state.messages.append({"role": "assistant", "content": final_text})
                except Exception as e:
                    err = f"Error: {str(e)[:200]}"
                    placeholder.markdown(err)
                    st.session_state.messages.append({"role": "assistant", "content": err})

    if st.button("🗑 Clear conversation"):
        st.session_state.messages = []
        st.session_state.tool_calls = []
        st.rerun()


with tab2:
    st.markdown("##### Live tool-call audit log")
    if not st.session_state.tool_calls:
        st.info("No tool calls yet. Start a conversation.")
    else:
        for tc in reversed(st.session_state.tool_calls[-20:]):
            args_str = ", ".join(f"{k}={v!r}" for k, v in tc["args"].items())
            result_preview = str(tc["result"])[:200]
            st.markdown(f"""
<div class='tool-call'>
<div style='color: #635BFF; font-weight: 600; margin-bottom: 4px;'>[{tc['timestamp']}] {tc['name']}({args_str})</div>
<div style='color: #525F7F; font-size: 11px;'>→ {result_preview}{'...' if len(str(tc['result'])) > 200 else ''}</div>
</div>
""", unsafe_allow_html=True)


with tab3:
    st.markdown("##### Product catalog")
    cat_filter = st.selectbox("Filter by category", ["All"] + sorted(set(p["category"] for p in PRODUCTS)))
    products_to_show = PRODUCTS if cat_filter == "All" else [p for p in PRODUCTS if p["category"] == cat_filter]
    cols = st.columns(3)
    for idx, p in enumerate(products_to_show):
        with cols[idx % 3]:
            stock_color = "#00A341" if p["stock"] > 10 else "#D4690C" if p["stock"] > 0 else "#D32F2F"
            stock_text = f"In stock ({p['stock']})" if p["stock"] > 10 else f"Low stock ({p['stock']})" if p["stock"] > 0 else "Out of stock"
            st.markdown(f"""
<div class='product-card'>
<div style='display: flex; justify-content: space-between; align-items: start; gap: 8px;'>
<div style='flex: 1;'>
<div style='font-size: 11px; color: #8898AA; text-transform: uppercase; letter-spacing: 0.4px; margin-bottom: 2px;'>{p['brand']} · {p['category']}</div>
<div style='font-size: 14px; font-weight: 600; color: #0A2540; margin-bottom: 4px;'>{p['name']}</div>
<div style='font-size: 12px; color: #525F7F; line-height: 1.4;'>{p['description']}</div>
</div>
<div style='font-size: 13px; font-weight: 600; color: #635BFF; white-space: nowrap;'>${p['price']:.2f}</div>
</div>
<div style='display: flex; justify-content: space-between; align-items: center; margin-top: 10px; padding-top: 10px; border-top: 1px solid #F0F2F5;'>
<span style='font-size: 11px; color: {stock_color}; font-weight: 500;'>● {stock_text}</span>
<span style='font-size: 11px; color: #525F7F;'>★ {p['rating']}</span>
</div>
</div>
""", unsafe_allow_html=True)


with tab4:
    st.markdown("##### Order history")
    if not st.session_state.orders:
        st.info("No orders yet.")
    else:
        for order in reversed(st.session_state.orders):
            discount_display = f"-${order['discount']:.2f}" if order['discount'] > 0 else "—"
            st.markdown(f"""
<div class='order-card'>
<div style='display: flex; justify-content: space-between; align-items: start; margin-bottom: 10px;'>
<div>
<div style='font-size: 14px; font-weight: 600; color: #0A2540;'>{order['product_name']}</div>
<div style='font-size: 11px; color: #525F7F; font-family: monospace; margin-top: 2px;'>{order['order_id']} · {order['txn_hash']}</div>
</div>
<div><span class='status-pill-success'>● Completed</span></div>
</div>
<div style='display: grid; grid-template-columns: 1fr 1fr 1fr 1fr; gap: 12px; padding-top: 10px; border-top: 1px solid #F0F2F5;'>
<div><div style='font-size: 10px; color: #8898AA; text-transform: uppercase;'>Subtotal</div><div style='font-size: 13px; font-weight: 500; color: #0A2540;'>${order['subtotal']:.2f}</div></div>
<div><div style='font-size: 10px; color: #8898AA; text-transform: uppercase;'>Discount</div><div style='font-size: 13px; font-weight: 500; color: #00A341;'>{discount_display}</div></div>
<div><div style='font-size: 10px; color: #8898AA; text-transform: uppercase;'>Total</div><div style='font-size: 13px; font-weight: 600; color: #635BFF;'>${order['total']:.2f}</div></div>
<div><div style='font-size: 10px; color: #8898AA; text-transform: uppercase;'>Delivery</div><div style='font-size: 13px; font-weight: 500; color: #0A2540;'>{order['estimated_delivery']}</div></div>
</div>
</div>
""", unsafe_allow_html=True)


st.markdown("""
<div class='footer'>🛒 ShopAgent AI · Built by Nakul Shriman Karthikeyan ·
<a href='https://linkedin.com/in/shriman-nakul' target='_blank'>LinkedIn</a> ·
<a href='https://nakul532.github.io' target='_blank'>Portfolio</a> ·
<a href='https://github.com/Nakul532' target='_blank'>GitHub</a>
</div>
""", unsafe_allow_html=True)
