import datetime
import os
import re
import sys
basedir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if basedir not in sys.path:
    sys.path.insert(0, basedir)

import pymysql
from decimal import Decimal
from config import Config
from groq import Groq

def remove_emojis(text):
    if not text:
        return ""
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"
        "\U0001F300-\U0001F5FF"
        "\U0001F680-\U0001F6FF"
        "\U0001F1E0-\U0001F1FF"
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "\U0001F900-\U0001F9FF"
        "\U0001FA00-\U0001FA6F"
        "\U0001FA70-\U0001FAFF"
        "\U00002600-\U000026FF"
        "]+", flags=re.UNICODE
    )
    cleaned = emoji_pattern.sub('', text)
    # Also strip double spaces left by removed emojis
    return re.sub(r' +', ' ', cleaned).strip()

def get_db_connection():
    try:
        return pymysql.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD or "",
            database=Config.DB_NAME,
            cursorclass=pymysql.cursors.DictCursor,
            connect_timeout=5
        )
    except Exception as e:
        print("RAG DB connection error:", e)
        return None

def format_inr(val):
    try:
        f = float(val or 0)
        return f"₹{f:,.2f}"
    except Exception:
        return "₹0.00"

def get_crm_ground_truth_context(query=""):
    """
    Extracts live, real-time structured operational and financial metrics 
    from the CRM database to ground the AI model with 100% factual accuracy.
    """
    conn = get_db_connection()
    if not conn:
        return "Database currently unavailable. Cannot retrieve live CRM context."

    context_lines = []
    now = datetime.datetime.now()
    today_str = now.strftime("%Y-%m-%d")
    context_lines.append(f"CURRENT SYSTEM TIMESTAMP: {now.strftime('%A, %d %B %Y, %I:%M:%S %p')}")
    context_lines.append(f"TODAY'S DATE: {today_str}\n")

    try:
        with conn.cursor() as cursor:
            # 1. TODAY'S EXECUTIVE SUMMARY
            cursor.execute("""
                SELECT 
                    (SELECT COUNT(*) FROM leads WHERE DATE(created_at) = CURRENT_DATE()) as today_leads,
                    (SELECT COUNT(*) FROM leads WHERE DATE(updated_at) = CURRENT_DATE()) as today_actions,
                    (SELECT COUNT(*) FROM followups WHERE DATE(followup_date) = CURRENT_DATE()) as today_followups,
                    (SELECT COUNT(*) FROM followups WHERE DATE(followup_date) = CURRENT_DATE() AND followup_status = 'completed') as today_followups_done,
                    (SELECT COUNT(*) FROM free_trials WHERE DATE(start_date) = CURRENT_DATE()) as today_trials,
                    (SELECT COUNT(*) FROM clients WHERE DATE(created_at) = CURRENT_DATE()) as today_clients
            """)
            today_kpi = cursor.fetchone() or {}

            # Today's Sales & Revenue
            cursor.execute("""
                SELECT 
                    COUNT(*) as today_orders_count,
                    COALESCE(SUM(gross_amount), 0) as today_gross_sales,
                    COALESCE(SUM(net_amount), 0) as today_net_sales,
                    COALESCE(SUM(tax_amount), 0) as today_tax_collected
                FROM sales_orders 
                WHERE order_status = 'approved' 
                AND DATE(COALESCE(payment_date, created_at)) = CURRENT_DATE()
            """)
            today_sales = cursor.fetchone() or {}

            # Today's Telephony Calling Talk Time
            cursor.execute("""
                SELECT 
                    COUNT(*) as today_calls_count,
                    COALESCE(SUM(duration), 0) as total_duration_sec,
                    COALESCE(SUM(billsec), 0) as total_talktime_sec,
                    SUM(CASE WHEN disposition = 'ANSWERED' THEN 1 ELSE 0 END) as answered_calls
                FROM crm_cdr 
                WHERE DATE(calldate) = CURRENT_DATE()
            """)
            today_calls = cursor.fetchone() or {}
            talktime_min = round(float(today_calls.get("total_talktime_sec", 0)) / 60, 1)

            context_lines.append("=== TODAY'S EXECUTIVE PERFORMANCE REPORT ===")
            context_lines.append(f"- Total Leads Ingested Today: {today_kpi.get('today_leads', 0)}")
            context_lines.append(f"- Today's Total Gross Earnings / Sales: {format_inr(today_sales.get('today_gross_sales', 0))} (Net Revenue: {format_inr(today_sales.get('today_net_sales', 0))}, GST Tax: {format_inr(today_sales.get('today_tax_collected', 0))})")
            context_lines.append(f"- Today's Approved Deals / Orders: {today_sales.get('today_orders_count', 0)}")
            context_lines.append(f"- Clients Converted Today: {today_kpi.get('today_clients', 0)}")
            context_lines.append(f"- Free Trials Activated Today: {today_kpi.get('today_trials', 0)}")
            context_lines.append(f"- Follow-ups Scheduled for Today: {today_kpi.get('today_followups', 0)} ({today_kpi.get('today_followups_done', 0)} completed)")
            context_lines.append(f"- Outbound Phone Calls Placed Today: {today_calls.get('today_calls_count', 0)} ({today_calls.get('answered_calls', 0)} connected)")
            context_lines.append(f"- Total Agent Talk Time Today: {talktime_min} minutes\n")

            # 2. MONTH-TO-DATE & ALL-TIME OVERVIEW
            cursor.execute("""
                SELECT 
                    COUNT(*) as month_orders,
                    COALESCE(SUM(gross_amount), 0) as month_gross,
                    COALESCE(SUM(net_amount), 0) as month_net
                FROM sales_orders
                WHERE order_status = 'approved'
                AND MONTH(COALESCE(payment_date, created_at)) = MONTH(CURRENT_DATE())
                AND YEAR(COALESCE(payment_date, created_at)) = YEAR(CURRENT_DATE())
            """)
            month_sales = cursor.fetchone() or {}

            cursor.execute("""
                SELECT 
                    (SELECT COUNT(*) FROM leads) as total_leads,
                    (SELECT COUNT(*) FROM clients WHERE client_status = 'active') as active_clients,
                    (SELECT COUNT(*) FROM users WHERE status = 1) as active_staff
            """)
            overall = cursor.fetchone() or {}

            context_lines.append("=== MONTH-TO-DATE & OVERALL METRICS ===")
            context_lines.append(f"- Month-to-Date Revenue (Gross): {format_inr(month_sales.get('month_gross', 0))} (Net: {format_inr(month_sales.get('month_net', 0))})")
            context_lines.append(f"- Month-to-Date Closed Deals: {month_sales.get('month_orders', 0)}")
            context_lines.append(f"- Total Leads in CRM Database: {overall.get('total_leads', 0)}")
            context_lines.append(f"- Total Active Paying Clients: {overall.get('active_clients', 0)}")
            context_lines.append(f"- Active Employees / Representatives: {overall.get('active_staff', 0)}\n")

            # 3. SALES LEADERBOARD (Top Representatives This Month)
            cursor.execute("""
                SELECT 
                    u.full_name, u.username,
                    COUNT(so.id) as deals_closed,
                    COALESCE(SUM(so.gross_amount), 0) as total_revenue
                FROM users u
                LEFT JOIN sales_orders so ON u.id = so.created_by_user_id 
                                         AND so.order_status = 'approved'
                                         AND MONTH(COALESCE(so.payment_date, so.created_at)) = MONTH(CURRENT_DATE())
                                         AND YEAR(COALESCE(so.payment_date, so.created_at)) = YEAR(CURRENT_DATE())
                WHERE u.status = 1
                GROUP BY u.id, u.full_name, u.username
                HAVING total_revenue > 0
                ORDER BY total_revenue DESC
                LIMIT 5
            """)
            leaders = cursor.fetchall()
            if leaders:
                context_lines.append("=== TOP SALES LEADERS (THIS MONTH) ===")
                for idx, ld in enumerate(leaders, 1):
                    context_lines.append(f"{idx}. {ld['full_name'] or ld['username']}: {ld['deals_closed']} deals closed | Total Sales: {format_inr(ld['total_revenue'])}")
                context_lines.append("")

            # 4. TODAY'S SALES ORDERS DETAIL
            cursor.execute("""
                SELECT 
                    so.order_number, so.invoice_name, so.product_name, so.plan_name,
                    so.gross_amount, so.payment_mode, so.created_by_name, so.state
                FROM sales_orders so
                WHERE so.order_status = 'approved'
                AND DATE(COALESCE(so.payment_date, so.created_at)) = CURRENT_DATE()
                ORDER BY so.id DESC
            """)
            today_orders = cursor.fetchall()
            if today_orders:
                context_lines.append("=== TODAY'S CLOSED ORDERS LIST ===")
                for o in today_orders:
                    context_lines.append(f"- Order #{o['order_number']}: Customer: {o['invoice_name']} ({o['state']}) | Product: {o['product_name']} ({o['plan_name']}) | Amount: {format_inr(o['gross_amount'])} via {o['payment_mode']} | Rep: {o['created_by_name']}")
                context_lines.append("")

            # 5. RECENT LEADS INGESTED TODAY
            cursor.execute("""
                SELECT 
                    l.id, l.name, l.mobile_number, l.city, l.state,
                    ls.source_name, st.status_name, u.full_name as owner_name
                FROM leads l
                LEFT JOIN lead_sources ls ON l.lead_source = ls.id
                LEFT JOIN lead_statuses st ON l.lead_status = st.id
                LEFT JOIN users u ON l.current_owner_user_id = u.id
                WHERE DATE(l.created_at) = CURRENT_DATE()
                ORDER BY l.id DESC
                LIMIT 10
            """)
            today_leads_sample = cursor.fetchall()
            if today_leads_sample:
                context_lines.append("=== SAMPLE OF LEADS RECEIVED TODAY ===")
                for ld in today_leads_sample:
                    context_lines.append(f"- Lead #{ld['id']}: {ld['name']} | City: {ld['city']}, {ld['state']} | Source: {ld['source_name']} | Status: {ld['status_name']} | Owner: {ld['owner_name'] or 'Unassigned'}")
                context_lines.append("")

            # 6. TODAY'S SCHEDULED FOLLOW-UPS
            cursor.execute("""
                SELECT 
                    f.followup_type, f.followup_status, f.followup_date, f.notes,
                    l.name as lead_name, f.created_by_name
                FROM followups f
                JOIN leads l ON f.lead_id = l.id
                WHERE DATE(f.followup_date) = CURRENT_DATE()
                ORDER BY f.followup_date ASC
            """)
            today_fl = cursor.fetchall()
            if today_fl:
                context_lines.append("=== TODAY'S SCHEDULED FOLLOW-UPS ===")
                for fl in today_fl:
                    time_str = fl['followup_date'].strftime("%I:%M %p") if fl['followup_date'] else "N/A"
                    context_lines.append(f"- [{time_str}] {fl['followup_type']} ({fl['followup_status'].upper()}) with {fl['lead_name']}: '{fl['notes']}' (Rep: {fl['created_by_name']})")
                context_lines.append("")

            # 7. PRODUCT CATALOG
            cursor.execute("SELECT id, product_name FROM products WHERE id IS NOT NULL")
            products = cursor.fetchall()
            if products:
                prod_names = [p['product_name'] for p in products]
                context_lines.append(f"=== AVAILABLE CRM PRODUCTS ===\n{', '.join(prod_names)}\n")

            # 8. TARGETED SEARCH IF USER ASKS ABOUT SPECIFIC LEAD OR CUSTOMER
            if query and len(query.strip()) >= 3:
                q_clean = query.strip()
                # Check if query matches a name or mobile
                cursor.execute("""
                    SELECT 
                        l.id, l.name, l.mobile_number, l.email, l.city, l.state,
                        ls.source_name, st.status_name, u.full_name as owner_name, l.comment
                    FROM leads l
                    LEFT JOIN lead_sources ls ON l.lead_source = ls.id
                    LEFT JOIN lead_statuses st ON l.lead_status = st.id
                    LEFT JOIN users u ON l.current_owner_user_id = u.id
                    WHERE l.name LIKE %s OR l.mobile_number LIKE %s OR l.email LIKE %s
                    LIMIT 3
                """, (f"%{q_clean}%", f"%{q_clean}%", f"%{q_clean}%"))
                matched_leads = cursor.fetchall()
                if matched_leads:
                    context_lines.append("=== SEARCH MATCHED LEADS IN DATABASE ===")
                    for ml in matched_leads:
                        context_lines.append(f"- Lead #{ml['id']} {ml['name']} | Mobile: {ml['mobile_number']} | City: {ml['city']} | Status: {ml['status_name']} | Owner: {ml['owner_name']} | Notes: {ml['comment']}")
                    context_lines.append("")

    except Exception as e:
        print("Error compiling RAG context:", e)
        context_lines.append(f"Notice: Some database tables could not be queried ({str(e)}).")
    finally:
        conn.close()

    return "\n".join(context_lines)


def generate_crm_ai_response(user_query, conversation_history=None):
    """
    RAG-grounded response generation using Groq API and real-time CRM database context.
    """
    if conversation_history is None:
        conversation_history = []

    api_key = Config.GROQ_API_KEY
    if not api_key:
        return {
            "success": False,
            "response": "Groq API key is not configured. Please set GROQ_API_KEY in your environment or .env file."
        }

    # Retrieve live ground truth from MySQL
    rag_context = get_crm_ground_truth_context(user_query)

    system_prompt = f"""You are ClientOS AI, the intelligence assistant for the ClientOS CRM & Sales Platform.
You have direct, real-time access to the company's live database.

Your job is to answer questions about company performance, today's report, earnings, sales orders, leads, follow-ups, clients, products, and employee activities accurately and professionally.

---
LIVE GROUND-TRUTH DATABASE SNAPSHOT:
{rag_context}
---

CRITICAL INSTRUCTIONS:
1. Ground your answers 100% in the live database snapshot above. Never invent or hallucinate financial numbers, names, or counts.
2. If asked "what is the report today?", "how much they earn today?", or similar questions:
   - State today's total earnings (e.g. ₹1,43,960.00 Gross / ₹1,22,000.00 Net) clearly upfront.
   - List the breakdown: total orders closed, total new leads ingested, calls placed, talk time, and follow-ups.
   - List the closed orders with customer names, products, and amounts in a clean markdown table.
3. Currency Formatting: Always format financial values using the Indian Rupee symbol (₹) (e.g., ₹1,43,960.00).
4. No Emojis: Do NOT use any emojis in your response. Keep the tone strictly professional, executive, and corporate.
5. Formatting: Use clean markdown with standard headings, bold text, bullet points, and structured tables.
"""

    messages = [{"role": "system", "content": system_prompt}]

    # Include recent conversation turns for context
    for turn in conversation_history[-6:]:
        if "role" in turn and "content" in turn:
            messages.append({"role": turn["role"], "content": turn["content"]})

    messages.append({"role": "user", "content": user_query})

    client = Groq(api_key=api_key)

    # List of candidate models in preference order
    candidate_models = [Config.GROQ_MODEL, "openai/gpt-oss-120b", "qwen/qwen3.8-27b", "openai/gpt-oss-20b"]

    last_error = None
    for model_name in candidate_models:
        if not model_name:
            continue
        try:
            start_time = datetime.datetime.now()
            completion = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.3,
                max_tokens=1500,
            )
            elapsed = (datetime.datetime.now() - start_time).total_seconds()
            reply_text = remove_emojis(completion.choices[0].message.content)

            return {
                "success": True,
                "response": reply_text,
                "model": model_name,
                "latency_seconds": round(elapsed, 2),
                "timestamp": datetime.datetime.now().strftime("%I:%M %p")
            }
        except Exception as e:
            last_error = e
            continue

    return {
        "success": False,
        "response": f"Failed to generate response from Groq API: {str(last_error)}"
    }

if __name__ == '__main__':
    print("Testing CRM RAG context generation...")
    print(get_crm_ground_truth_context("Aarav"))
    print("\nTesting CRM RAG response...")
    ans = generate_crm_ai_response("what is the report today and how much did we earn today?")
    print("AI Response:\n", ans.get("response"))
