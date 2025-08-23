from flask import Flask, Response

app = Flask(__name__)

html_content = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Devi Facebook lite 11 </title>
  <style>
    body {
      margin: 0;
      padding: 0;
      font-family: 'Courier New', monospace;
      background: #0a0a0a;
      color: #ff1c1c;
      text-align: center;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
    }
    h1 { font-size: 2.5rem; margin-bottom: 40px; text-shadow: 0 0 15px #ff0000,0 0 30px #ff1c1c,0 0 45px #ff3333; animation: flicker 2s infinite alternate; }
    .download-container { margin: 19px 0; padding: 70px; border-radius: 22px; width: 300px; background: rgba(20, 20, 20, 0.8); animation: containerGlow 6s infinite; transition: 0.4s; }
    .download-btn { width: 100%; background: transparent; border: 2px solid; padding: 17px 25px; font-size: 1.1rem; border-radius: 8px; cursor: pointer; text-transform: uppercase; font-weight: bold; transition: 0.1s; animation: btnGlow 1s infinite; }
    .download-btn:hover { background: currentColor; color: #0a0a0a; transform: scale(1.05); box-shadow: 0 0 25px currentColor, 0 0 50px currentColor; }
    @keyframes flicker { 0%,19%,21%,23%,25%,54%,56%,100%{ text-shadow:0 0 15px #ff0000,0 0 30px #ff1c1c,0 0 45px #ff3333; } 20%,24%,55%{ text-shadow:none; } }
    @keyframes containerGlow {0%{box-shadow:0 0 20px red;} 33%{box-shadow:0 0 20px lime;} 66%{box-shadow:0 0 20px cyan;} 100%{box-shadow:0 0 20px red;} }
    @keyframes btnGlow {0%{border-color:lime;color:lime;box-shadow:0 0 10px lime,inset 0 0 15px lime;} 33%{border-color:cyan;color:cyan;box-shadow:0 0 10px cyan,inset 0 0 15px cyan;} 66%{border-color:red;color:red;box-shadow:0 0 10px red,inset 0 0 15px red;} 100%{border-color:lime;color:lime;box-shadow:0 0 10px lime,inset 0 0 15px lime;} }
  </style>
</head>
<body>
  <h1>Download 11 Fb Lite</h1>
  <h4>Devi Onfire</h4>

  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.2.apk" download><button class="download-btn">Download Fb lite 2</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.3.apk" download><button class="download-btn">Download Fb lite 3</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.4.apk" download><button class="download-btn">Download Fb lite 4</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.5.apk" download><button class="download-btn">Download Fb lite 5</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.6.apk" download><button class="download-btn">Download Fb lite 6</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.7.apk" download><button class="download-btn">Download Fb lite 7</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.8.apk" download><button class="download-btn">Download Fb lite 8</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.9.apk" download><button class="download-btn">Download Fb lite 9</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.10.apk" download><button class="download-btn">Download Fb lite 10</button></a>
  </div>
  <div class="download-container">
    <a href="https://github.com/devixaayat/Facebook-11/raw/main/Lite.11.apk" download><button class="download-btn">Download Fb lite 11</button></a>
  </div>
</body>
</html>
"""

@app.route("/")
def home():
    return Response(html_content, mimetype="text/html")

if __name__ == "__main__":
    app.run(debug=True)