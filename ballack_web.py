from flask import Flask, request
import socket
app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def home():
    result = "Results will appear here..."
    if request.method == "POST":
        t = request.form.get("target")
        try:
            ip = socket.gethostbyname(t)
            result = f"{t} is ALIVE<br>IP: {ip}<br><br>"
            for p in [80,443]:
                s = socket.socket()
                s.settimeout(1)
                r = s.connect_ex((t,p))
                if r==0:
                    result += f"Port {p} OPEN<br>"
                else:
                    result += f"Port {p} CLOSED<br>"
                s.close()
        except:
            result = f"{t} is DEAD"
    return f"""
    <body style='background:black;color:white;text-align:center;font-family:Arial;padding:20px;'>
    <h1 style='color:#00ff00;'>BALLACK SCANNER</h1>
    <form method='POST'>
    <input name='target' placeholder='Enter website e.g google.com' style='padding:15px;width:90%;font-size:18px;'>
    <br><br>
    <button style='padding:15px;background:#00ff00;font-size:20px;font-weight:bold;'>START SCAN</button>
    </form>
    <div style='background:#111;padding:20px;margin-top:20px;text-align:left;font-size:18px;'>{result}</div>
    <p>Made by Ballack</p>
    </body>
    """

app.run(host="0.0.0.0", port=5000)
