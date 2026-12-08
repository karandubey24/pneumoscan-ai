"""Soft, colourful UI pieces for PneumoScan AI (CSS, illustrations, cards).

This file does not import Streamlit, so it is easy to test on its own.
"""


def _h(s):
    """Remove indentation and blank lines so Markdown never treats the HTML as code."""
    return "".join(line.strip() for line in s.strip().splitlines())


CSS = _h("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');
.stApp,[data-testid="stAppViewContainer"]{background:linear-gradient(180deg,#FFF6FB 0%,#F3EEFF 48%,#E9F8F4 100%);}
[data-testid="stHeader"]{background:transparent;}
.block-container{padding-top:2.2rem;padding-bottom:3rem;max-width:1050px;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#F3EEFF,#FFF0F6);}
.pn,.pn *{font-family:'Nunito','Segoe UI',system-ui,sans-serif;box-sizing:border-box;}
.pn-hero{display:flex;align-items:center;justify-content:space-between;gap:28px;padding:30px 36px;border-radius:32px;background:linear-gradient(135deg,#D4C8FF 0%,#FFC4DA 55%,#FFE3BA 100%);box-shadow:0 16px 40px rgba(123,108,246,.22);margin-bottom:18px;overflow:hidden;}
.pn-hero-text{flex:1 1 55%;}
.pn-hero-art{flex:0 0 300px;}
.pn-lungs{width:100%;height:auto;display:block;filter:drop-shadow(0 10px 18px rgba(123,108,246,.25));}
.pn-badge{display:inline-block;padding:6px 14px;border-radius:999px;background:rgba(255,255,255,.7);color:#5B4BC4;font-weight:700;font-size:.82rem;}
.pn-hero h1{margin:14px 0 6px;font-size:3rem;font-weight:800;color:#2B2350;line-height:1.05;padding:0;}
.pn-hero p{margin:0 0 14px;color:#4A3F7A;font-size:1.05rem;line-height:1.5;max-width:520px;}
.pn-chips span{display:inline-block;margin:0 8px 8px 0;padding:7px 14px;border-radius:999px;background:#fff;color:#4A3F7A;font-weight:700;font-size:.85rem;box-shadow:0 4px 12px rgba(75,63,122,.1);}
.pn-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:6px 0 18px;}
.pn-step{background:rgba(255,255,255,.85);border-radius:24px;padding:18px 20px;box-shadow:0 8px 22px rgba(123,108,246,.12);}
.pn-ico{width:48px;height:48px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:1.5rem;margin-bottom:10px;}
.pn-step h4{margin:0 0 4px;font-size:1.05rem;font-weight:800;color:#2B2350;padding:0;}
.pn-step p{margin:0;color:#5E5586;font-size:.92rem;line-height:1.45;}
.pn-verdict{display:flex;gap:16px;align-items:center;padding:20px 24px;border-radius:26px;margin:14px 0 8px;border:2px solid;}
.pn-verdict.ok{background:#E3F8EE;border-color:#9ADFBF;color:#1F6B4F;}
.pn-verdict.flag{background:#FFEAE4;border-color:#FFB8A8;color:#8A3B2C;}
.pn-v-emoji{font-size:2.6rem;line-height:1;}
.pn-verdict h3{margin:0 0 4px;font-size:1.5rem;font-weight:800;padding:0;color:inherit;}
.pn-verdict p{margin:0 0 8px;font-size:.98rem;line-height:1.45;}
.pn-score{display:inline-block;padding:5px 12px;border-radius:999px;background:rgba(255,255,255,.75);font-size:.85rem;}
.pn-meterwrap{padding:16px 14px 6px;}
.pn-meter{position:relative;height:16px;border-radius:999px;background:linear-gradient(90deg,#A8E6CF 0%,#FFE9A8 55%,#FFB3A3 100%);}
.pn-dot{position:absolute;top:-6px;width:28px;height:28px;border-radius:50%;background:#fff;border:5px solid #7B6CF6;transform:translateX(-50%);box-shadow:0 4px 10px rgba(123,108,246,.4);}
.pn-tick{position:absolute;top:-7px;width:4px;height:30px;border-radius:2px;background:#2B2350;opacity:.55;transform:translateX(-50%);}
.pn-scale{display:flex;justify-content:space-between;margin-top:12px;color:#6B6194;font-size:.82rem;font-weight:700;}
.pn-legend{margin-top:6px;color:#6B6194;font-size:.82rem;}
.pn-cap{margin:10px 0 6px;font-weight:800;color:#4A3F7A;font-size:1rem;}
[data-testid="stImage"] img{border-radius:22px;box-shadow:0 10px 26px rgba(123,108,246,.2);}
[data-testid="stFileUploaderDropzone"]{background:rgba(255,255,255,.8);border:2px dashed #B7A8FF;border-radius:24px;}
.pn-empty{text-align:center;padding:26px 18px;border-radius:26px;background:rgba(255,255,255,.65);border:2px dashed #D8CCFF;margin-top:12px;color:#5E5586;}
.pn-empty svg{width:150px;height:auto;}
.pn-empty h4{margin:8px 0 4px;color:#2B2350;font-weight:800;padding:0;}
.pn-empty p{margin:0;}
.pn-card{background:rgba(255,255,255,.88);border-radius:24px;padding:20px 24px;box-shadow:0 8px 22px rgba(123,108,246,.12);margin-bottom:14px;color:#4A3F7A;}
.pn-card h4{margin:0 0 8px;color:#2B2350;font-weight:800;padding:0;}
.pn-card p{margin:0 0 6px;line-height:1.55;}
.pn-card ul{margin:0;padding-left:20px;line-height:1.7;}
.pn-table{width:100%;border-collapse:separate;border-spacing:0;font-size:.92rem;}
.pn-table th{background:#EFE9FF;color:#4A3F7A;padding:10px 12px;text-align:center;}
.pn-table td{padding:10px 12px;text-align:center;border-bottom:1px solid #F0EAFF;}
.pn-table th:first-child,.pn-table td:first-child{text-align:left;}
.pn-table tr.best td{background:#FFF3F8;font-weight:800;}
.pn-side{background:rgba(255,255,255,.8);border-radius:20px;padding:14px 16px;margin-bottom:12px;color:#4A3F7A;font-size:.92rem;}
.pn-side h4{margin:0 0 6px;color:#2B2350;font-weight:800;padding:0;}
.pn-side p{margin:0;line-height:1.5;}
.pn-side ul{margin:6px 0 0;padding-left:18px;line-height:1.6;}
.pn-side.warn{background:#FFF1E6;}
.pn-foot{text-align:center;margin-top:28px;color:#7A70A0;font-size:.85rem;line-height:1.6;}
.pn-float{animation:pnFloat 5s ease-in-out infinite;}
.pn-float2{animation:pnFloat 7s ease-in-out infinite reverse;}
@keyframes pnFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@media (max-width:760px){.pn-hero{flex-direction:column;padding:24px;}.pn-hero-art{flex-basis:auto;width:70%;}.pn-hero h1{font-size:2.3rem;}.pn-steps{grid-template-columns:1fr;}}
@media (prefers-reduced-motion:reduce){.pn-float,.pn-float2{animation:none;}}
</style>
""")

LUNGS = _h("""
<svg class="pn-lungs" viewBox="0 0 320 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Friendly illustration of a pair of lungs">
<defs>
<linearGradient id="pnL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF8FB5"/><stop offset="1" stop-color="#FFC7A0"/></linearGradient>
<linearGradient id="pnT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9C8CFF"/><stop offset="1" stop-color="#7B6CF6"/></linearGradient>
<radialGradient id="pnG" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
</defs>
<circle cx="160" cy="132" r="122" fill="url(#pnG)"/>
<rect x="150" y="26" width="20" height="82" rx="10" fill="url(#pnT)"/>
<path d="M160 98 C160 124 134 126 112 146" stroke="#7B6CF6" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M160 98 C160 124 186 126 208 146" stroke="#7B6CF6" stroke-width="12" fill="none" stroke-linecap="round"/>
<path d="M120 66 C78 74 50 128 50 190 C50 226 70 242 100 238 C128 234 146 214 146 180 L146 96 C146 80 136 64 120 66 Z" fill="url(#pnL)"/>
<path d="M200 66 C242 74 270 128 270 190 C270 226 250 242 220 238 C192 234 174 214 174 180 L174 96 C174 80 184 64 200 66 Z" fill="url(#pnL)"/>
<path d="M96 120 C84 150 80 176 84 204" stroke="#fff" stroke-opacity=".55" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M122 150 C112 168 110 186 114 204" stroke="#fff" stroke-opacity=".4" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M224 120 C236 150 240 176 236 204" stroke="#fff" stroke-opacity=".55" stroke-width="6" fill="none" stroke-linecap="round"/>
<path d="M198 150 C208 168 210 186 206 204" stroke="#fff" stroke-opacity=".4" stroke-width="5" fill="none" stroke-linecap="round"/>
<ellipse cx="86" cy="104" rx="14" ry="8" fill="#fff" fill-opacity=".35" transform="rotate(-30 86 104)"/>
<ellipse cx="234" cy="104" rx="14" ry="8" fill="#fff" fill-opacity=".35" transform="rotate(30 234 104)"/>
<g class="pn-float"><circle cx="38" cy="62" r="9" fill="#A8E6CF"/><circle cx="288" cy="88" r="7" fill="#FFE29A"/><circle cx="278" cy="34" r="5" fill="#fff"/><circle cx="30" cy="150" r="5" fill="#fff"/></g>
<g class="pn-float2"><path d="M72 28 l4 11 11 4 -11 4 -4 11 -4 -11 -11 -4 11 -4 z" fill="#FFE29A"/><path d="M262 150 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3 z" fill="#fff"/><path d="M290 190 h14 M297 183 v14" stroke="#A8E6CF" stroke-width="4" stroke-linecap="round"/><path d="M18 100 h12 M24 94 v12" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>
</svg>
""")

FILM = _h("""
<svg viewBox="0 0 160 120" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration of an X-ray film">
<defs><linearGradient id="pnF" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFC2FF"/><stop offset="1" stop-color="#FFC4DA"/></linearGradient></defs>
<rect x="22" y="8" width="116" height="104" rx="14" fill="url(#pnF)"/>
<rect x="32" y="18" width="96" height="84" rx="8" fill="#fff" fill-opacity=".55"/>
<path d="M80 26 V96" stroke="#7B6CF6" stroke-width="4" stroke-linecap="round" opacity=".55"/>
<path d="M74 36 C56 38 46 54 46 72 C46 86 54 92 64 90 C72 88 74 80 74 70 Z" fill="#fff" fill-opacity=".85"/>
<path d="M86 36 C104 38 114 54 114 72 C114 86 106 92 96 90 C88 88 86 80 86 70 Z" fill="#fff" fill-opacity=".85"/>
<path d="M126 14 l3 8 8 3 -8 3 -3 8 -3 -8 -8 -3 8 -3 z" fill="#FFE29A"/>
</svg>
""")


def hero():
    return _h(f"""
<div class="pn pn-hero"><div class="pn-hero-text"><span class="pn-badge">BCA Project &middot; Galgotias University</span>
<h1>PneumoScan AI</h1>
<p>A friendly chest X-ray helper. Upload an X-ray to get a quick screening result, plus a colourful map of where the AI looked.</p>
<div class="pn-chips"><span>🫁 Pneumonia screening</span><span>🔥 Grad-CAM heat map</span><span>🎓 Educational demo</span></div></div>
<div class="pn-hero-art">{LUNGS}</div></div>
""")


def steps():
    items = [("📤", "1. Upload", "Pick a chest X-ray (JPG or PNG).", "#E6DEFF"),
             ("🧠", "2. AI checks", "MobileNetV2 gives a score from 0 to 1.", "#FFDDE8"),
             ("🔥", "3. See the map", "A heat map shows where the AI looked.", "#D9F5EA")]
    cards = "".join(f'<div class="pn-step"><div class="pn-ico" style="background:{c}">{e}</div><h4>{t}</h4><p>{d}</p></div>'
                    for e, t, d, c in items)
    return f'<div class="pn pn-steps">{cards}</div>'


def verdict(prob, thr):
    if prob >= thr:
        cls, emoji = "flag", "🫁"
        title = "Possible pneumonia pattern"
        text = "The AI found patterns that can look like pneumonia. Please show this X-ray to a doctor."
    else:
        cls, emoji = "ok", "✨"
        title = "No pneumonia pattern found"
        text = "The AI did not find a pneumonia-like pattern. This is not a diagnosis, and only a doctor can decide."
    return _h(f'<div class="pn pn-verdict {cls}"><div class="pn-v-emoji">{emoji}</div><div><h3>{title}</h3><p>{text}</p>'
              f'<span class="pn-score">Model score: <b>{prob:.2f}</b> &middot; threshold {thr:.2f}</span></div></div>')


def meter(prob, thr):
    pos = max(0.0, min(1.0, prob)) * 100
    tick = max(0.0, min(1.0, thr)) * 100
    return _h(f'<div class="pn pn-meterwrap"><div class="pn-meter"><span class="pn-tick" style="left:{tick:.1f}%"></span>'
              f'<span class="pn-dot" style="left:{pos:.1f}%"></span></div>'
              f'<div class="pn-scale"><span>0 &middot; low</span><span>1 &middot; high</span></div>'
              f'<div class="pn-legend">White dot = model score &nbsp;&nbsp; Dark line = threshold</div></div>')


def caption(text):
    return f'<div class="pn pn-cap">{text}</div>'


def heat_legend():
    return ('<div class="pn pn-legend">Red and yellow = areas the AI focused on most. '
            'Blue = areas it paid little attention to.</div>')


def empty_state():
    return _h(f'<div class="pn pn-empty">{FILM}<h4>No X-ray yet</h4><p>Upload an image above and the result will appear here.</p></div>')


def info_cards():
    return _h("""
<div class="pn pn-steps">
<div class="pn-step"><div class="pn-ico" style="background:#E6DEFF">📚</div><h4>It learned from examples</h4><p>The AI practised on thousands of labelled chest X-rays (a public dataset) until it could tell Normal from Pneumonia.</p></div>
<div class="pn-step"><div class="pn-ico" style="background:#FFDDE8">🎯</div><h4>It gives a score</h4><p>A score near 1 means the image looks like pneumonia. A score near 0 means it looks normal.</p></div>
<div class="pn-step"><div class="pn-ico" style="background:#D9F5EA">🔥</div><h4>It shows its work</h4><p>Grad-CAM paints a heat map on the X-ray so you can see which areas pushed the AI towards its answer.</p></div>
</div>
""")


def results_card():
    return _h("""
<div class="pn pn-card"><h4>How well does it work? (878 unseen test images)</h4>
<table class="pn-table"><tr><th>Model</th><th>AUC</th><th>Recall</th><th>Precision</th><th>Missed pneumonia</th></tr>
<tr><td>Baseline CNN</td><td>0.953</td><td>0.779</td><td>0.984</td><td>136</td></tr>
<tr class="best"><td>MobileNetV2 (used here)</td><td>0.990</td><td>0.961</td><td>0.978</td><td>24</td></tr>
<tr><td>ResNet50</td><td>0.995</td><td>0.966</td><td>0.983</td><td>21</td></tr></table>
<p style="margin-top:10px">Recall = how many real pneumonia images were caught. ResNet50 is only slightly higher, and from one run, so the app keeps the smaller MobileNetV2.</p></div>
""")


def limits_card():
    return _h("""
<div class="pn pn-card"><h4>Please remember</h4><ul>
<li>This is an educational prototype, <b>not a medical device</b>. Never use it to make health decisions.</li>
<li>It was trained on one public dataset that is probably from young patients at a single hospital, so it may not work on adults or other hospitals.</li>
<li>It only separates Normal from Pneumonia. It cannot find other diseases.</li>
<li>It cannot check that an uploaded picture is really a chest X-ray.</li>
<li>It can miss real cases and it can raise false alarms.</li>
</ul></div>
""")


def sidebar_html():
    return _h("""
<div class="pn pn-side"><h4>About this project</h4><p><b>PneumoScan AI</b> classifies chest X-rays as Normal or Pneumonia.</p>
<ul><li>Model: MobileNetV2 (transfer learning)</li><li>Test AUC: 0.990</li><li>Pneumonia recall: 0.961</li><li>Public Kaggle dataset</li></ul></div>
<div class="pn pn-side warn"><h4>🔒 Privacy</h4><p>This app does not save your image. Still, please do not upload real patient X-rays to a public website.</p></div>
""")


def footer():
    return _h("""
<div class="pn pn-foot">Made with 💜 by Basu, Karan Dubey and Jatin<br>
Guide: Shivani Tripathi, Assistant Professor<br>
School of Computer Applications and Technology, Galgotias University</div>
""")
