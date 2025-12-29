import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta

# ---------------- EMAIL CONFIG ----------------
SENDER_EMAIL = "cm505551@gmail.com"
SENDER_PASSWORD = "ahkw xdpy uxnb lvpo"

# ---------------- UI ----------------
st.set_page_config(page_title="Loan Reminder App", page_icon="💰")

st.title("💰 Aditya's Paisa Wasoli System")

st.write("Dynamic reminder for multiple people")

# ---------------- INPUTS ----------------
borrower_name = st.text_input("Borrower Name")
principal = st.number_input("Principal Amount (₹)", min_value=0, step=1000)
interest_rate = st.number_input("Interest Rate (%)", min_value=0.0, step=0.5)
months = st.number_input("Duration (Months)", min_value=0, step=1)
duration_days_input = st.number_input("Duration (Days)", min_value=0, step=1)

given_date = st.date_input("Amount Given Date")
receiver_email = st.text_input("Send Reminder To (Your Email)")

# ---------------- CALCULATION ----------------
if principal and interest_rate and (months or duration_days_input):
    # Convert months+days roughly into months for interest formula
    effective_months = months + (duration_days_input / 30)
    interest_amount = (principal * interest_rate * effective_months) / 100
    total_amount = int(principal + interest_amount)

    # Exact duration in days and hours based on user inputs
    total_days = months * 30 + duration_days_input
    total_hours = total_days * 24

    st.subheader("📊 Calculation")
    st.write(f"Interest: ₹{int(interest_amount):,}")
    st.write(f"Total Amount to Receive: ₹{total_amount:,}")
    st.write(f"Duration (Input): {months} month(s) and {duration_days_input} day(s)")
    st.write(f"Duration (Approx): {total_days} day(s) ~ {total_hours} hour(s)")

    # Simple due-date check for a timer-style message
    try:
        due_date = given_date + timedelta(days=total_days)
        today_date = datetime.now().date()
        if due_date == today_date:
            st.success("⏰ Payment is due TODAY based on the entered duration.")
        elif due_date < today_date:
            st.warning("⌛ The entered duration has already passed (payment overdue).")
        else:
            st.info(f"📅 Payment due on: {due_date}")
    except Exception:
        pass

# ---------------- EMAIL FUNCTION ----------------
def send_email():
    today = datetime.now().strftime("%d %b %Y")

    subject = f"Payment Reminder – ₹{total_amount:,} Due Today"

    body = f"""
Hi,

Reminder for today: {today}

Loan Details:
Borrower Name: {borrower_name}
Amount Given On: {given_date}

Principal: ₹{principal:,}
Interest Rate: {interest_rate}%
Duration: {months} month(s) and {duration_days_input} day(s)
Approx Duration in Days: {months * 30 + duration_days_input} day(s)
Approx Duration in Hours: {(months * 30 + duration_days_input) * 24} hour(s)

👉 Amount to receive today:
₹{total_amount:,}

Please follow up today.

– Automated Loan Reminder
"""

    msg = MIMEMultipart()
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, SENDER_PASSWORD)
    server.send_message(msg)
    server.quit()

# ---------------- BUTTON ----------------
if st.button("📧 Send Reminder Email"):
    if borrower_name and principal and interest_rate and receiver_email:
        try:
            send_email()
            st.success("✅ Reminder email sent successfully!")
        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please fill all required fields")
