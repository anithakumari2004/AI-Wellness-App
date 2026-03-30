import streamlit as st
import smtplib
from email.message import EmailMessage

# -------------------------------
# PRODUCTIVITY FUNCTION
# -------------------------------
def calculate_productivity(sleep, work, stress_pred, screen):
    penalty = 2.5 if stress_pred == 1 else 0
    sleep_deficit = max(0, 8 - sleep)
    screen_penalty = max(0, screen - 5)

    score = (work / (work + penalty + sleep_deficit + screen_penalty + 0.1)) * 100
    return round(min(score, 100), 2)

# -------------------------------
# SMART STRESS LOGIC
# -------------------------------
def predict_stress(sleep, work, exercise, screen):
    if sleep < 6 or work > 10 or exercise == "No" or screen > 6:
        return 1   # High Stress
    else:
        return 0   # Normal

# -------------------------------
# EMAIL FUNCTION (BEAUTIFUL UI)
# -------------------------------
def send_email(to_email, name, pred, score, screen):
    sender = "anitakumari48281@gmail.com"
    password = "lfvp mwmo ueiq vbei"

    msg = EmailMessage()
    msg['Subject'] = f"Wellness Report: {score}%"
    msg['From'] = sender
    msg['To'] = to_email

    msg.set_content("Your AI wellness report is ready.")

    msg.add_alternative(f"""
    <html>
      <body style="font-family: Arial; background:#f4f6f8; padding:20px;">
        <div style="max-width:500px; margin:auto; background:white; padding:20px; border-radius:10px;">
          
          <h2 style="text-align:center; color:#4CAF50;">AI Wellness Report</h2>

          <p>Hello <b>{name}</b>,</p>

          <div style="background:#f1f1f1; padding:15px; border-radius:8px;">
            <p><b>Stress Level:</b> {"High ⚠️" if pred==1 else "Normal ✅"}</p>
            <p><b>Productivity Score:</b> {score}%</p>
            <p><b>Screen Time:</b> {screen} hrs</p>
          </div>

          {"<p style='color:red;'><b>⚠️ You are under high stress.</b></p>"
           "<ul>"
           "<li>Reduce screen time</li>"
           "<li>Sleep 7–8 hours</li>"
           "<li>Take breaks during work</li>"
           "<li>Try meditation or exercise</li>"
           "</ul>"
           "<p>💡 Take care of your health!</p>"
           if pred==1 else

           "<p style='color:green;'><b>✅ Great! You are doing well.</b></p>"
           "<ul>"
           "<li>Maintain your routine</li>"
           "<li>Keep screen time balanced</li>"
           "</ul>"
           "<p>🌟 Keep it up!</p>"
          }

          <hr>

          <p style="font-size:12px; color:gray;">
            This is an AI-generated report for awareness only.
          </p>

          <p style="text-align:center;">Stay Healthy 💚</p>

        </div>
      </body>
    </html>
    """, subtype='html')

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(sender, password)
    server.send_message(msg)
    server.quit()

# -------------------------------
# STREAMLIT UI
# -------------------------------
st.set_page_config(page_title="AI Wellness App", page_icon="💚")

st.title("💚 AI Wellness & Productivity Analyzer")

name = st.text_input("Enter your name")
email = st.text_input("Enter your email")
sleep = st.slider("Sleep Hours", 0, 12, 7)
work = st.slider("Work Hours", 0, 16, 8)
screen = st.slider("Screen Time (Hours)", 0, 12, 4)
exercise = st.selectbox("Exercise?", ["Yes", "No"])

if st.button("Analyze"):
    
    # VALIDATION
    if not name or "@" not in email:
        st.error("Please enter valid details")

    elif sleep + work + screen > 24:
        st.error("❌ Total hours cannot exceed 24. Please adjust your inputs.")

    else:
        pred = predict_stress(sleep, work, exercise, screen)
        score = calculate_productivity(sleep, work, pred, screen)

        st.success("Analysis Complete!")

        st.write(f"Stress Level: {'High' if pred==1 else 'Normal'}")
        st.write(f"Productivity Score: {score}%")

        send_email(email, name, pred, score, screen)

        st.info("Email sent successfully!")