from flask import jsonify, render_template, request, session
from utils.crm_rag import generate_crm_ai_response, get_crm_ground_truth_context

def ai_chat_routes(app):
    @app.route("/ai-assistant", methods=["GET"])
    def ai_assistant_page():
        if not session.get("user_uuid"):
            from flask import redirect, url_for
            return redirect(url_for("login"))
        return render_template(
            "ai/assistant.html",
            active_group="ai_assistant",
            active_page="ai_assistant",
            page_title="AI Copilot & CRM Intelligence"
        )

    @app.route("/api/ai/chat", methods=["POST"])
    def api_ai_chat():
        if not session.get("user_uuid"):
            return jsonify({"success": False, "message": "Unauthorized"}), 401

        data = request.get_json(silent=True) or {}
        user_message = data.get("message", "").strip()
        history = data.get("history", [])

        if not user_message:
            return jsonify({"success": False, "message": "Message cannot be empty."}), 400

        result = generate_crm_ai_response(user_message, history)
        return jsonify(result)

    @app.route("/api/ai/quick-stats", methods=["GET"])
    def api_ai_quick_stats():
        if not session.get("user_uuid"):
            return jsonify({"success": False, "message": "Unauthorized"}), 401

        try:
            from config import get_db_connection
            conn = get_db_connection()
            if not conn:
                return jsonify({"success": False, "message": "DB error"}), 500

            with conn.cursor() as cursor:
                cursor.execute("""
                    SELECT 
                        (SELECT COUNT(*) FROM leads WHERE DATE(created_at) = CURRENT_DATE()) as today_leads,
                        (SELECT COALESCE(SUM(gross_amount), 0) FROM sales_orders WHERE order_status = 'approved' AND DATE(COALESCE(payment_date, created_at)) = CURRENT_DATE()) as today_sales,
                        (SELECT COUNT(*) FROM sales_orders WHERE order_status = 'approved' AND DATE(COALESCE(payment_date, created_at)) = CURRENT_DATE()) as today_orders,
                        (SELECT COUNT(*) FROM followups WHERE DATE(followup_date) = CURRENT_DATE()) as today_followups
                """)
                stats = cursor.fetchone() or {}
                today_sales_fmt = f"₹{float(stats.get('today_sales', 0)):,.2f}"

            conn.close()
            return jsonify({
                "success": True,
                "today_leads": stats.get("today_leads", 0),
                "today_sales": today_sales_fmt,
                "today_orders": stats.get("today_orders", 0),
                "today_followups": stats.get("today_followups", 0)
            })
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500
