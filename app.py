from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>App Docker - Wandja Grace</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
        }
        .card {
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 50px 60px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.2);
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }
        .emoji { font-size: 60px; margin-bottom: 20px; }
        h1 { font-size: 2em; margin-bottom: 10px; color: #e94560; }
        p { font-size: 1.1em; color: #a8dadc; margin-top: 15px; }
        .badge {
            display: inline-block;
            background: #e94560;
            color: white;
            padding: 8px 20px;
            border-radius: 20px;
            margin-top: 25px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="card">
        <div class="emoji">🐳</div>
        <h1>Bonjour à tous !</h1>
        <p>Ceci est une simple application conteneurisée avec Docker</p>
        <div class="badge">par Wandja Grace</div>
    </div>
</body>
</html>
''')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)