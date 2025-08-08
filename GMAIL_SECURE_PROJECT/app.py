from flask import Flask, render_template, request, redirect, url_for, session
import smtplib
from email.message import EmailMessage

app = Flask(__name__)
app.secret_key = 'gmail_secure_secret'

# 🔐 Gmail credentials (Use your actual Gmail and App Password here)
EMAIL_ADDRESS = 'kkcuteheart143@gmail.com'
EMAIL_PASSWORD = 'zcnprimfwwlnnqxr'

# Dummy user (for login demo)
USER_DB = {
    'admin': 'password123'
}
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in USER_DB and USER_DB[username] == password:
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            return "Invalid credentials!"
    return render_template('login.html')

# ✅ Add this route for dashboard and sending email
@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        to_email = request.form['to_email']
        subject = request.form['subject']
        body = request.form['body']

        try:
            msg = EmailMessage()
            msg['Subject'] = subject
            msg['From'] = EMAIL_ADDRESS
            msg['To'] = to_email
            msg.set_content(body)

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                smtp.send_message(msg)

            return "<h3>Email sent successfully!</h3>"
        except Exception as e:
            return f"<h3>Error sending email: {e}</h3>"

    return '''
    <html>
    <head>
        <title>Secure Gmail Dashboard</title>
        <style>
            body {
                background: linear-gradient(135deg, #4285f4 0%, #34a853 100%);
                font-family: 'Segoe UI', Arial, sans-serif;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                margin: 0;
                overflow: hidden;
            }
            .animated-bg {
                position: fixed;
                top: 0; left: 0; width: 100vw; height: 100vh;
                z-index: 0;
                pointer-events: none;
            }
            .container {
                background: rgba(255,255,255,0.95);
                padding: 32px 40px 40px 40px;
                border-radius: 20px;
                box-shadow: 0 12px 40px rgba(0,0,0,0.18);
                display: flex;
                flex-direction: column;
                align-items: center;
                min-width: 350px;
                z-index: 1;
                position: relative;
            }
            h2 {
                margin-bottom: 24px;
                color: #222;
                letter-spacing: 1px;
            }
            form {
                display: flex;
                flex-direction: column;
                width: 100%;
                gap: 16px;
            }
            input, textarea {
                padding: 10px;
                border: 1px solid #bdbdbd;
                border-radius: 8px;
                font-size: 1rem;
                width: 100%;
                box-sizing: border-box;
                background: #f7fafd;
                transition: border 0.2s;
            }
            input:focus, textarea:focus {
                border: 1.5px solid #4285f4;
                outline: none;
            }
            button {
                background: linear-gradient(90deg, #4285f4 60%, #34a853 100%);
                color: #fff;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-size: 1rem;
                font-weight: 600;
                cursor: pointer;
                box-shadow: 0 2px 8px rgba(66,133,244,0.15);
                transition: background 0.2s, transform 0.1s;
            }
            button:hover {
                background: linear-gradient(90deg, #3367d6 60%, #0f9d58 100%);
                transform: translateY(-2px) scale(1.03);
            }
            /* 3D Animated Cube with Glow and Color Shift */
            .cube {
                width: 70px;
                height: 70px;
                margin-bottom: 28px;
                perspective: 600px;
                filter: drop-shadow(0 0 16px #4285f4aa);
            }
            .cube-inner {
                width: 100%;
                height: 100%;
                position: relative;
                transform-style: preserve-3d;
                animation: spin-cube 3s infinite cubic-bezier(.68,-0.55,.27,1.55);
            }
            .cube-face {
                position: absolute;
                width: 70px;
                height: 70px;
                background: linear-gradient(135deg, #4285f4 60%, #34a853 100%);
                opacity: 0.92;
                border: 2.5px solid #fff;
                box-sizing: border-box;
                box-shadow: 0 0 24px 4px #4285f433, 0 0 0 1px #34a85333;
                transition: background 0.8s;
            }
            .cube-face.front  { transform: rotateY(0deg) translateZ(35px);}
            .cube-face.back   { transform: rotateY(180deg) translateZ(35px);}
            .cube-face.right  { transform: rotateY(90deg) translateZ(35px);}
            .cube-face.left   { transform: rotateY(-90deg) translateZ(35px);}
            .cube-face.top    { transform: rotateX(90deg) translateZ(35px);}
            .cube-face.bottom { transform: rotateX(-90deg) translateZ(35px);}
            @keyframes spin-cube {
                0%   { transform: rotateX(0deg) rotateY(0deg);}
                30%  { transform: rotateX(60deg) rotateY(120deg);}
                60%  { transform: rotateX(180deg) rotateY(240deg);}
                100% { transform: rotateX(360deg) rotateY(360deg);}
            }
            /* Floating animated circles for background */
            .circle {
                position: absolute;
                border-radius: 50%;
                opacity: 0.18;
                animation: float 12s infinite alternate;
                background: radial-gradient(circle at 30% 30%, #fff 0%, #4285f4 100%);
            }
            .circle.c1 { width: 180px; height: 180px; left: 10vw; top: 12vh; animation-delay: 0s;}
            .circle.c2 { width: 120px; height: 120px; right: 8vw; top: 18vh; animation-delay: 2s;}
            .circle.c3 { width: 90px; height: 90px; left: 20vw; bottom: 10vh; animation-delay: 4s;}
            .circle.c4 { width: 140px; height: 140px; right: 18vw; bottom: 8vh; animation-delay: 6s;}
            @keyframes float {
                0% { transform: translateY(0) scale(1);}
                100% { transform: translateY(-40px) scale(1.08);}
            }
        </style>
    </head>
    <body>
        <div class="animated-bg">
            <div class="circle c1"></div>
            <div class="circle c2"></div>
            <div class="circle c3"></div>
            <div class="circle c4"></div>
        </div>
        <div class="container">
            <div class="cube">
                <div class="cube-inner">
                    <div class="cube-face front"></div>
                    <div class="cube-face back"></div>
                    <div class="cube-face right"></div>
                    <div class="cube-face left"></div>
                    <div class="cube-face top"></div>
                    <div class="cube-face bottom"></div>
                </div>
            </div>
            <h2>Welcome to Secure Gmail Dashboard</h2>
            <form method="POST">
                <label>To:</label>
                <input type="email" name="to_email" required>
                <label>Subject:</label>
                <input type="text" name="subject" required>
                <label>Message:</label>
                <textarea name="body" required rows="5"></textarea>
                <button type="submit">Send Secure Email</button>
            </form>
        </div>
    </body>
    </html>
    '''

if __name__ == "__main__":
    # Use 'ssl_context="adhoc"' to generate a self-signed certificate for HTTPS
    app.run(debug=True)

