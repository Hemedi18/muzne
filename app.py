from flask import Flask, render_template_string

app = Flask(__name__)


@app.route("/")
def home():
    return render_template_string("""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>PaaS Practical Session</title>
    <style>
        :root {
            color-scheme: light;
            --ink: #192c27;
            --muted: #68766e;
            --paper: #f5f6ef;
            --green: #245b45;
            --lime: #c7e36b;
        }
        * { box-sizing: border-box; }
        body {
            min-height: 100vh;
            margin: 0;
            display: grid;
            place-items: center;
            padding: 28px;
            color: var(--ink);
            background-color: var(--paper);
            background-image: radial-gradient(#c6cec2 0.8px, transparent 0.8px);
            background-size: 22px 22px;
            font-family: "Trebuchet MS", "Segoe UI", sans-serif;
        }
        main {
            width: min(100%, 760px);
            overflow: hidden;
            border: 1px solid #dce2d8;
            border-radius: 10px;
            background: #fffefa;
            box-shadow: 0 24px 70px #233d2c1a;
            animation: arrive 650ms ease-out both;
        }
        .topline {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 22px 30px;
            border-bottom: 1px solid #e8ebe3;
            color: var(--muted);
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.2px;
            text-transform: uppercase;
        }
        .status { display: inline-flex; align-items: center; gap: 9px; }
        .status::before {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #79a948;
            content: "";
        }
        .content { padding: clamp(34px, 8vw, 68px); }
        .eyebrow {
            margin: 0 0 18px;
            color: var(--green);
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
        }
        h1 {
            max-width: 590px;
            margin: 0;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(38px, 8vw, 68px);
            font-weight: 500;
            line-height: 1.06;
        }
        h1 span { color: var(--green); }
        .intro {
            margin: 22px 0 38px;
            color: var(--muted);
            font-size: 16px;
            line-height: 1.7;
        }
        .student {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            padding: 20px 22px;
            border-left: 4px solid var(--lime);
            background: #f3f6ed;
        }
        .label {
            display: block;
            margin-bottom: 7px;
            color: var(--muted);
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 1.2px;
            text-transform: uppercase;
        }
        .name { font-family: Georgia, "Times New Roman", serif; font-size: 22px; }
        .reg {
            flex: none;
            padding: 9px 12px;
            border: 1px solid #d6dfcc;
            border-radius: 4px;
            color: var(--green);
            font-size: 13px;
            font-weight: 700;
        }
        @keyframes arrive {
            from { opacity: 0; transform: translateY(12px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @media (max-width: 480px) {
            body { padding: 16px; }
            .topline { padding: 18px 20px; font-size: 10px; }
            .student { align-items: flex-start; flex-direction: column; gap: 14px; }
        }
        @media (prefers-reduced-motion: reduce) {
            *, *::before, *::after { animation-duration: 0.01ms !important; }
        }
    </style>
</head>
<body>
    <main>
        <div class="topline">
            <span>PaaS Practical Session</span>
            <span class="status">Online</span>
        </div>
        <section class="content">
            <p class="eyebrow">Welcome</p>
            <h1>Hello from <span>PaaS Practical Session!</span></h1>
            <p class="intro">A simple cloud computing practical, presented by</p>
            <div class="student">
                <div>
                    <span class="label">Student</span>
                    <span class="name">Zakia Said Hamis</span>
                </div>
                <span class="reg">24/BIT/023</span>
            </div>
        </section>
    </main>
</body>
</html>""")


if __name__ == "__main__":
    app.run()
