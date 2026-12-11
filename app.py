import base64
import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Hala & Rahul — Catch My Heart ❤️",
    page_icon="💘",
    layout="centered",
)

# Custom styling for the Streamlit page
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff0f5 0%, #ffe0ea 50%, #ffd6e4 100%);
    }
    .main-title {
        text-align: center;
        color: #c9184a;
        font-family: 'Trebuchet MS', sans-serif;
        margin-bottom: 0;
    }
    .subtitle {
        text-align: center;
        color: #7a3e54;
        font-size: 1.05rem;
        margin-top: 4px;
        margin-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Sidebar Customization ---
with st.sidebar:
    st.header("💕 Personalize Your Love Game")
    gf_name = st.text_input("Her Name (Catcher)", value="Hala")
    bf_name = st.text_input("Your Name (Runner)", value="Rahul")

    difficulty = st.select_slider(
        "How fast does Rahul run?",
        options=["Easy (Slow & Sweet)", "Medium (Playful)", "Hard (Catch me if you can!)"],
        value="Medium (Playful)",
    )

    target_score = st.slider("Catches needed to unlock the letter", min_value=5, max_value=15, value=8)

    st.divider()
    st.subheader("💭 Reasons You Love & Miss Her")
    st.caption("One message per line — she unlocks one every time she catches you!")
    default_reasons = "\n".join(
        [
            "I miss your smile more than words can ever explain 🥺💕",
            "No matter how busy my day gets, you're always my favorite thought 💭❤️",
            "Even when I run in this game, my heart only runs toward you 💘",
            "I miss the sound of your laugh—it fixes everything instantly ✨",
            "Every little thing reminds me of you when we're apart 🌸",
            "I just wish I could reach through this screen and hold your hand 🤝💖",
            "You are the best thing that ever happened to me, Hala 🥰",
            "Almost there... come claim your giant hug! 🤗❤️",
        ]
    )
    reasons_text = st.text_area("Unlockable Love Notes", value=default_reasons, height=180)

    st.divider()
    st.subheader("💌 Her Secret Love Letter")
    love_letter = st.text_area(
        "Letter inside the sealed envelope",
        value=(
            "My dearest Hala,\n\n"
            "I made this little game just to put a smile on your face, because honestly, "
            "I miss you so much today.\n\n"
            "Being away from you makes me realize how deeply I love every tiny thing about you—"
            "your voice, your laugh, your warmth, and the way you make everything feel like home. "
            "No matter the distance or how busy life gets, my heart is completely yours.\n\n"
            "I love you endlessly, and I'm counting down every moment until I get to hold you again.\n\n"
            "Forever yours,\nRahul ❤️"
        ),
        height=180,
    )

    coupon_text = st.text_input(
        "Coupon Promise",
        value="🎟️ Redeemable anytime for 1,000 tight hugs, endless kisses & a date night of your choice!",
    )

    st.divider()
    st.subheader("📸 Override Photos (Optional)")
    st.caption("Your GitHub photos load automatically. Upload here only to test a different photo temporarily.")
    gf_photo = st.file_uploader("Upload Hala's photo", type=["png", "jpg", "jpeg", "webp"])
    bf_photo = st.file_uploader("Upload Rahul's photo", type=["png", "jpg", "jpeg", "webp"])


safe_gf = gf_name.strip() or "Hala"
safe_bf = bf_name.strip() or "Rahul"

st.markdown(f'<h1 class="main-title">💘 Catch {safe_bf}\'s Heart! 💘</h1>', unsafe_allow_html=True)
st.markdown(
    f'<p class="subtitle">Hey <b>{safe_gf}</b>! Catch <b>{safe_bf}</b> to unlock little notes about how much he loves & misses you 💕</p>',
    unsafe_allow_html=True,
)


def encode_image(uploaded_file):
    if uploaded_file is None:
        return None
    bytes_data = uploaded_file.getvalue()
    b64 = base64.b64encode(bytes_data).decode("utf-8")
    mime = uploaded_file.type or "image/png"
    return f"data:{mime};base64,{b64}"


def load_local_images(base_name):
    """Loads all matching photos from `<base_name>_photos/` folder or `<base_name>*.*` in the repo root."""
    folder = Path(__file__).parent
    mime_map = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
    }
    images = []

    # 1. Check dedicated folder, e.g., rahul_photos/ or hala_photos/
    sub_folder = folder / f"{base_name.lower()}_photos"
    if sub_folder.is_dir():
        for file_path in sorted(sub_folder.iterdir()):
            if file_path.is_file() and file_path.suffix.lower() in mime_map:
                b64 = base64.b64encode(file_path.read_bytes()).decode("utf-8")
                images.append(f"data:{mime_map[file_path.suffix.lower()]};base64,{b64}")

    # 2. Check files in the main folder starting with base_name (e.g., rahul.jpg, rahul1.png)
    for file_path in sorted(folder.iterdir()):
        if (
            file_path.is_file()
            and file_path.stem.lower().startswith(base_name.lower())
            and file_path.suffix.lower() in mime_map
        ):
            b64 = base64.b64encode(file_path.read_bytes()).decode("utf-8")
            images.append(f"data:{mime_map[file_path.suffix.lower()]};base64,{b64}")

    return images


uploaded_gf = encode_image(gf_photo)
uploaded_bf = encode_image(bf_photo)

gf_imgs_data = [uploaded_gf] if uploaded_gf else load_local_images("hala")
bf_imgs_data = [uploaded_bf] if uploaded_bf else load_local_images("rahul")

reasons_list = [line.strip() for line in reasons_text.splitlines() if line.strip()]
if not reasons_list:
    reasons_list = ["I love and miss you so much! ❤️"]

# Slower, smoother speeds so photos are easy to see
diff_map = {
    "Easy (Slow & Sweet)": {"speed": 1.5, "dodge": 0.05, "playerSpeed": 5.5},
    "Medium (Playful)": {"speed": 2.1, "dodge": 0.09, "playerSpeed": 5.8},
    "Hard (Catch me if you can!)": {"speed": 3.0, "dodge": 0.15, "playerSpeed": 6.2},
}
settings = diff_map[difficulty]

config_json = json.dumps(
    {
        "gfName": safe_gf,
        "bfName": safe_bf,
        "targetScore": target_score,
        "loveLetter": love_letter,
        "couponText": coupon_text,
        "reasons": reasons_list,
        "gfImgs": gf_imgs_data,
        "bfImgs": bf_imgs_data,
        "bfSpeed": settings["speed"],
        "dodgeStrength": settings["dodge"],
        "playerSpeed": settings["playerSpeed"],
    }
).replace("</", "<\\/")

html_template = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body {
    margin: 0;
    padding: 4px;
    font-family: 'Trebuchet MS', 'Segoe UI', sans-serif;
    display: flex;
    flex-direction: column;
    align-items: center;
    background: transparent;
  }
  #hud {
    width: 100%;
    max-width: 640px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: white;
    padding: 9px 16px;
    border-radius: 16px;
    box-shadow: 0 4px 14px rgba(201, 24, 74, 0.14);
    margin-bottom: 8px;
    color: #c9184a;
    font-weight: bold;
    font-size: 15px;
    gap: 8px;
  }
  #sound-btn {
    background: #fff0f5;
    border: 1.5px solid #ff9eb5;
    border-radius: 999px;
    padding: 4px 10px;
    cursor: pointer;
    font-size: 14px;
    color: #c9184a;
    font-weight: bold;
  }
  #meter-wrap {
    width: 100%;
    max-width: 640px;
    background: rgba(255, 255, 255, 0.85);
    border-radius: 999px;
    padding: 4px;
    margin-bottom: 8px;
    border: 1.5px solid #ffb3c6;
    position: relative;
    height: 24px;
    overflow: hidden;
  }
  #meter-fill {
    height: 100%;
    width: 0%;
    border-radius: 999px;
    background: linear-gradient(90deg, #ff758f, #ff4d6d, #c9184a);
    transition: width 0.35s ease;
  }
  #meter-label {
    position: absolute;
    inset: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    font-weight: bold;
    color: #7a1c38;
    text-shadow: 0 0 6px rgba(255,255,255,0.9);
  }
  #canvas-wrap {
    position: relative;
    width: 100%;
    max-width: 640px;
  }
  canvas {
    width: 100%;
    height: auto;
    display: block;
    border-radius: 20px;
    background: linear-gradient(180deg, #fffafd 0%, #ffe9f1 100%);
    border: 3px solid #ff9eb5;
    box-shadow: 0 8px 25px rgba(201, 24, 74, 0.18);
    touch-action: none;
    cursor: pointer;
  }
  #note-banner {
    width: 100%;
    max-width: 640px;
    margin-top: 10px;
    background: white;
    border: 2px solid #ffb3c6;
    border-radius: 16px;
    padding: 11px 16px;
    text-align: center;
    color: #6b213a;
    font-size: 14.5px;
    line-height: 1.4;
    box-shadow: 0 4px 14px rgba(201, 24, 74, 0.1);
    min-height: 52px;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.25s ease;
  }
  #note-banner.pop {
    transform: scale(1.03);
    border-color: #ff4d6d;
    background: #fff5f8;
  }
  #win-overlay {
    display: none;
    position: absolute;
    inset: 0;
    background: rgba(255, 240, 246, 0.96);
    border-radius: 20px;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    text-align: center;
    padding: 20px 18px;
    border: 3px solid #ff4d6d;
    overflow-y: auto;
    animation: popIn 0.45s ease;
  }
  @keyframes popIn {
    from { transform: scale(0.9); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
  }
  #win-overlay h2 {
    color: #c9184a;
    font-size: 24px;
    margin: 4px 0 6px 0;
  }
  #envelope-box {
    background: linear-gradient(135deg, #fff 0%, #ffe6ee 100%);
    border: 2.5px dashed #ff4d6d;
    border-radius: 18px;
    padding: 24px 20px;
    max-width: 440px;
    width: 100%;
    margin: 12px 0;
    cursor: pointer;
    box-shadow: 0 8px 20px rgba(201, 24, 74, 0.15);
    transition: transform 0.2s ease;
  }
  #envelope-box:hover { transform: scale(1.03); }
  .env-icon {
    font-size: 52px;
    display: block;
    animation: floatEnv 1.8s ease-in-out infinite;
  }
  @keyframes floatEnv {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-6px); }
  }
  #letter-card {
    display: none;
    background: #fffdf9;
    border: 2px solid #ff8fa3;
    border-radius: 16px;
    padding: 16px 18px;
    color: #4a1c2d;
    font-size: 14.5px;
    line-height: 1.55;
    max-width: 480px;
    width: 100%;
    text-align: left;
    white-space: pre-wrap;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.06);
    margin: 8px 0 12px 0;
    animation: popIn 0.35s ease;
  }
  #coupon-badge {
    display: none;
    background: #fff0f5;
    border: 2px dashed #c9184a;
    border-radius: 12px;
    padding: 9px 14px;
    color: #a4133c;
    font-weight: bold;
    font-size: 13.5px;
    max-width: 480px;
    width: 100%;
    margin-bottom: 12px;
  }
  .btn-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 4px;
  }
  .action-btn {
    background: linear-gradient(135deg, #ff4d6d, #c9184a);
    color: white;
    border: none;
    padding: 10px 22px;
    border-radius: 999px;
    font-size: 14.5px;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(201, 24, 74, 0.3);
    transition: transform 0.15s ease;
  }
  .action-btn:hover { transform: scale(1.05); }
  .hug-btn {
    background: linear-gradient(135deg, #ff85a2, #ff4d6d);
  }
  #hug-feedback {
    color: #c9184a;
    font-size: 13px;
    font-weight: bold;
    margin-top: 8px;
    min-height: 18px;
  }
</style>
</head>
<body>

<div id="hud">
  <span>❤️ Caught: <span id="score">0</span> / <span id="target">8</span></span>
  <span id="timer">⏱️ 0.0s</span>
  <button id="sound-btn" title="Toggle cute chimes">🔊 Sound</button>
</div>

<div id="meter-wrap">
  <div id="meter-fill"></div>
  <div id="meter-label">💕 Catch Rahul to unlock his secret love letter (0%)</div>
</div>

<div id="canvas-wrap">
  <canvas id="game" width="640" height="440"></canvas>

  <div id="win-overlay">
    <h2 id="win-title">🎉 You Caught My Heart! 🎉</h2>
    <p id="stats-line" style="color:#8a435c; font-weight:bold; font-size:13.5px; margin: 0 0 8px 0;"></p>

    <div id="envelope-box">
      <span class="env-icon">💌</span>
      <div style="color:#c9184a; font-weight:bold; font-size:17px; margin-top:6px;">
        A Love Letter From <span id="env-from">Rahul</span>
      </div>
      <div style="color:#7a3e54; font-size:13.5px; margin-top:4px;">
        Tap to open & read how much he misses you ✨
      </div>
    </div>

    <div id="letter-card"></div>
    <div id="coupon-badge"></div>

    <div class="btn-row">
      <button id="hug-btn" class="action-btn hug-btn" style="display:none;">Send Rahul a Hug 🤗</button>
      <button id="play-again" class="action-btn">Play Again 💕</button>
    </div>
    <div id="hug-feedback"></div>
  </div>
</div>

<div id="note-banner">
  💌 Catch <b style="margin:0 4px;" id="banner-bf"></b> to unlock the first note he wrote for you...
</div>

<script>
const CFG = __CONFIG_JSON__;

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const scoreEl = document.getElementById("score");
const targetEl = document.getElementById("target");
const timerEl = document.getElementById("timer");
const soundBtn = document.getElementById("sound-btn");
const meterFill = document.getElementById("meter-fill");
const meterLabel = document.getElementById("meter-label");
const noteBanner = document.getElementById("note-banner");
const bannerBf = document.getElementById("banner-bf");
const winOverlay = document.getElementById("win-overlay");
const winTitle = document.getElementById("win-title");
const statsLine = document.getElementById("stats-line");
const envelopeBox = document.getElementById("envelope-box");
const envFrom = document.getElementById("env-from");
const letterCard = document.getElementById("letter-card");
const couponBadge = document.getElementById("coupon-badge");
const hugBtn = document.getElementById("hug-btn");
const hugFeedback = document.getElementById("hug-feedback");
const playAgainBtn = document.getElementById("play-again");

targetEl.textContent = CFG.targetScore;
bannerBf.textContent = CFG.bfName;
envFrom.textContent = CFG.bfName;
winTitle.textContent = `💖 ${CFG.gfName} Caught ${CFG.bfName}'s Heart! 💖`;
letterCard.textContent = CFG.loveLetter;
couponBadge.textContent = CFG.couponText;

let soundEnabled = true;
let audioCtx = null;

function playChime(freqs) {
  if (!soundEnabled) return;
  try {
    if (!audioCtx) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      audioCtx = new AC();
    }
    if (audioCtx.state === "suspended") audioCtx.resume();
    const now = audioCtx.currentTime;
    freqs.forEach((f, idx) => {
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(f, now + idx * 0.08);
      gain.gain.setValueAtTime(0.08, now + idx * 0.08);
      gain.gain.exponentialRampToValueAtTime(0.001, now + idx * 0.08 + 0.32);
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      osc.start(now + idx * 0.08);
      osc.stop(now + idx * 0.08 + 0.34);
    });
  } catch (e) {}
}

soundBtn.addEventListener("click", () => {
  soundEnabled = !soundEnabled;
  soundBtn.textContent = soundEnabled ? "🔊 Sound" : "🔇 Muted";
});

function loadImage(src) {
  if (!src) return null;
  const img = new Image();
  img.src = src;
  return img;
}

const gfImages = (CFG.gfImgs || []).map(loadImage).filter(Boolean);
const bfImages = (CFG.bfImgs || []).map(loadImage).filter(Boolean);
let gfImgIndex = 0;
let bfImgIndex = 0;

const teases = [
  "I miss you! 🥺",
  "Catch me for a hug! 🤗",
  "Too slow! 😜",
  "Thinking of you! 💭",
  "Hold my hand! 🤝💕",
  "My heart is yours! ❤️",
  "Almost got me! 🥰"
];
const catchWords = [
  "I love you! ❤️",
  "Missed you! 🥺",
  "Mwah! 😘",
  "+1 Big Hug! 🤗",
  "Forever yours! 💘"
];

let keys = {};
let pointerTarget = null;
let score = 0;
let won = false;
let finalHugFrames = 0;
let overlayShown = false;
let finalElapsed = 0;
let startTime = performance.now();
let invulnFrames = 0;
let hugsSent = 0;

// Bigger circles so faces are super clear!
let gf = { x: 120, y: 220, r: 36 };
let bf = {
  x: 500, y: 220, r: 44,
  vx: -CFG.bfSpeed, vy: CFG.bfSpeed * 0.65,
  speech: "I miss you! Catch me 💕",
  speechTimer: 130
};

let particles = [];
let floatingTexts = [];
let bgHearts = Array.from({ length: 16 }, () => ({
  x: Math.random() * canvas.width,
  y: Math.random() * canvas.height,
  size: 10 + Math.random() * 14,
  speed: 0.3 + Math.random() * 0.5,
  alpha: 0.14 + Math.random() * 0.16
}));

function updateMeter() {
  const pct = Math.min(100, Math.round((score / CFG.targetScore) * 100));
  meterFill.style.width = pct + "%";
  if (pct === 0) {
    meterLabel.textContent = `💕 Catch ${CFG.bfName} to unlock his secret love letter (0%)`;
  } else if (pct < 50) {
    meterLabel.textContent = `💗 Missing you... (${pct}%)`;
  } else if (pct < 100) {
    meterLabel.textContent = `💖 Almost in your arms! (${pct}%)`;
  } else {
    meterLabel.textContent = `💘 ${CFG.bfName}'s heart is 100% yours!`;
  }
}

function showNoteBanner(msg, prefix) {
  noteBanner.textContent = "";
  const strong = document.createElement("strong");
  strong.style.marginRight = "6px";
  strong.style.color = "#c9184a";
  strong.textContent = prefix;
  const span = document.createElement("span");
  span.textContent = msg;
  noteBanner.appendChild(strong);
  noteBanner.appendChild(span);

  noteBanner.classList.remove("pop");
  void noteBanner.offsetWidth;
  noteBanner.classList.add("pop");
}

function resetGame() {
  score = 0;
  won = false;
  finalHugFrames = 0;
  overlayShown = false;
  hugsSent = 0;
  gfImgIndex = 0;
  bfImgIndex = 0;
  startTime = performance.now();
  invulnFrames = 0;
  gf.x = 120; gf.y = 220;
  bf.x = 500; bf.y = 220;
  bf.vx = -CFG.bfSpeed;
  bf.vy = CFG.bfSpeed * 0.65;
  bf.speech = "I miss you! Catch me 💕";
  bf.speechTimer = 120;
  particles = [];
  floatingTexts = [];
  pointerTarget = null;
  scoreEl.textContent = "0";
  updateMeter();

  noteBanner.textContent = `💌 Catch ${CFG.bfName} to unlock the first note he wrote for you...`;
  noteBanner.classList.remove("pop");

  winOverlay.style.display = "none";
  envelopeBox.style.display = "block";
  letterCard.style.display = "none";
  couponBadge.style.display = "none";
  hugBtn.style.display = "none";
  hugFeedback.textContent = "";
}

playAgainBtn.addEventListener("click", resetGame);

envelopeBox.addEventListener("click", () => {
  playChime([523.25, 659.25, 783.99, 1046.5]);
  envelopeBox.style.display = "none";
  letterCard.style.display = "block";
  couponBadge.style.display = "block";
  hugBtn.style.display = "inline-block";
});

hugBtn.addEventListener("click", () => {
  hugsSent++;
  playChime([659.25, 783.99, 987.77]);
  hugFeedback.textContent =
    hugsSent === 1
      ? `🤗 Virtual hug delivered straight to ${CFG.bfName}'s heart! 💞`
      : `💞 ${hugsSent} giant hugs sent to ${CFG.bfName}! (Screenshot this so he owes you them!)`;
});

window.addEventListener("keydown", (e) => {
  const k = e.key.toLowerCase();
  keys[k] = true;
  if (["arrowup", "arrowdown", "arrowleft", "arrowright", " "].includes(k)) {
    e.preventDefault();
  }
  pointerTarget = null;
});
window.addEventListener("keyup", (e) => {
  keys[e.key.toLowerCase()] = false;
});

function setPointer(clientX, clientY) {
  const rect = canvas.getBoundingClientRect();
  const scaleX = canvas.width / rect.width;
  const scaleY = canvas.height / rect.height;
  pointerTarget = {
    x: (clientX - rect.left) * scaleX,
    y: (clientY - rect.top) * scaleY
  };
}

canvas.addEventListener("mousemove", (e) => setPointer(e.clientX, e.clientY));
canvas.addEventListener("mouseleave", () => { pointerTarget = null; });
canvas.addEventListener("touchstart", (e) => {
  e.preventDefault();
  if (e.touches[0]) setPointer(e.touches[0].clientX, e.touches[0].clientY);
}, { passive: false });
canvas.addEventListener("touchmove", (e) => {
  e.preventDefault();
  if (e.touches[0]) setPointer(e.touches[0].clientX, e.touches[0].clientY);
}, { passive: false });

function spawnHearts(x, y, count = 14) {
  const emojis = ["❤️", "💖", "💕", "💘", "✨", "🥰"];
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const speed = 1.5 + Math.random() * 4.2;
    particles.push({
      x, y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed - 1,
      life: 48 + Math.random() * 24,
      maxLife: 72,
      emoji: emojis[Math.floor(Math.random() * emojis.length)],
      size: 14 + Math.random() * 10
    });
  }
}

function clampPos(entity) {
  entity.x = Math.max(entity.r + 6, Math.min(canvas.width - entity.r - 6, entity.x));
  entity.y = Math.max(entity.r + 6, Math.min(canvas.height - entity.r - 6, entity.y));
}

function update() {
  for (const h of bgHearts) {
    h.y -= h.speed;
    if (h.y < -20) {
      h.y = canvas.height + 20;
      h.x = Math.random() * canvas.width;
    }
  }

  if (!won) {
    const elapsed = (performance.now() - startTime) / 1000;
    timerEl.textContent = "⏱️ " + elapsed.toFixed(1) + "s";

    let dx = 0, dy = 0;
    if (keys["arrowleft"] || keys["a"]) dx -= 1;
    if (keys["arrowright"] || keys["d"]) dx += 1;
    if (keys["arrowup"] || keys["w"]) dy -= 1;
    if (keys["arrowdown"] || keys["s"]) dy += 1;

    if (dx !== 0 || dy !== 0) {
      const len = Math.hypot(dx, dy);
      gf.x += (dx / len) * CFG.playerSpeed;
      gf.y += (dy / len) * CFG.playerSpeed;
    } else if (pointerTarget) {
      const pdx = pointerTarget.x - gf.x;
      const pdy = pointerTarget.y - gf.y;
      const dist = Math.hypot(pdx, pdy);
      if (dist > 3) {
        const moveDist = Math.min(dist, CFG.playerSpeed * 1.12);
        gf.x += (pdx / dist) * moveDist;
        gf.y += (pdy / dist) * moveDist;
      }
    }
    clampPos(gf);

    // Smooth, gentle Rahul AI so his photo is easy to see
    const awayX = bf.x - gf.x;
    const awayY = bf.y - gf.y;
    const dist = Math.hypot(awayX, awayY) || 1;

    if (dist < 165) {
      bf.vx += (awayX / dist) * CFG.dodgeStrength;
      bf.vy += (awayY / dist) * CFG.dodgeStrength;
    }

    bf.vx += (Math.random() - 0.5) * 0.08;
    bf.vy += (Math.random() - 0.5) * 0.08;

    const curSpeed = Math.hypot(bf.vx, bf.vy) || 1;
    const targetSpd = CFG.bfSpeed * (invulnFrames > 0 ? 1.15 : 1.0);
    bf.vx = (bf.vx / curSpeed) * targetSpd;
    bf.vy = (bf.vy / curSpeed) * targetSpd;

    bf.x += bf.vx;
    bf.y += bf.vy;

    if (bf.x <= bf.r + 6 || bf.x >= canvas.width - bf.r - 6) {
      bf.vx *= -1;
      bf.x = Math.max(bf.r + 6, Math.min(canvas.width - bf.r - 6, bf.x));
    }
    if (bf.y <= bf.r + 6 || bf.y >= canvas.height - bf.r - 6) {
      bf.vy *= -1;
      bf.y = Math.max(bf.r + 6, Math.min(canvas.height - bf.r - 6, bf.y));
    }

    if (bf.speechTimer > 0) {
      bf.speechTimer--;
    } else if (Math.random() < 0.014) {
      bf.speech = teases[Math.floor(Math.random() * teases.length)];
      bf.speechTimer = 100;
    }

    if (invulnFrames > 0) {
      invulnFrames--;
    } else if (Math.hypot(gf.x - bf.x, gf.y - bf.y) < gf.r + bf.r - 8) {
      score++;
      scoreEl.textContent = score;
      updateMeter();
      spawnHearts(bf.x, bf.y, 18);

      const note = CFG.reasons[(score - 1) % CFG.reasons.length];
      showNoteBanner(note, `💌 Note ${score}/${CFG.targetScore}:`);

      const word = catchWords[Math.floor(Math.random() * catchWords.length)];
      floatingTexts.push({ x: bf.x, y: bf.y - bf.r - 6, text: word, life: 48 });

      if (score >= CFG.targetScore) {
        won = true;
        finalElapsed = elapsed;
        playChime([523.25, 659.25, 783.99, 1046.5]);
        spawnHearts((gf.x + bf.x) / 2, (gf.y + bf.y) / 2, 42);
        bf.speech = "I love you so much! ❤️";
        bf.speechTimer = 120;
      } else {
        playChime([587.33, 783.99]);
        if (bfImages.length > 1) bfImgIndex = (bfImgIndex + 1) % bfImages.length;
        if (gfImages.length > 1) gfImgIndex = (gfImgIndex + 1) % gfImages.length;

        invulnFrames = 26;
        let nx, ny;
        for (let tries = 0; tries < 10; tries++) {
          nx = (bf.r + 25) + Math.random() * (canvas.width - (bf.r + 25) * 2);
          ny = (bf.r + 25) + Math.random() * (canvas.height - (bf.r + 25) * 2);
          if (Math.hypot(nx - gf.x, ny - gf.y) > 200) break;
        }
        bf.x = nx;
        bf.y = ny;
        bf.speech = teases[Math.floor(Math.random() * teases.length)];
        bf.speechTimer = 95;
      }
    }
  } else {
    // Reunited Hug Finale! Move both side-by-side in center
    finalHugFrames++;
    const centerX = canvas.width / 2;
    const centerY = canvas.height / 2 + 12;
    gf.x += (centerX - 42 - gf.x) * 0.08;
    gf.y += (centerY - gf.y) * 0.08;
    bf.x += (centerX + 42 - bf.x) * 0.08;
    bf.y += (centerY - bf.y) * 0.08;

    if (finalHugFrames % 14 === 0 && !overlayShown) {
      spawnHearts(centerX, centerY - 35, 8);
    }

    if (finalHugFrames > 78 && !overlayShown) {
      overlayShown = true;
      statsLine.textContent = `${CFG.gfName} caught ${CFG.bfName} ${CFG.targetScore} times in ${finalElapsed.toFixed(1)}s — and unlocked his heart!`;
      winOverlay.style.display = "flex";
    }
  }

  for (let i = particles.length - 1; i >= 0; i--) {
    const p = particles[i];
    p.x += p.vx;
    p.y += p.vy;
    p.vy += 0.05;
    p.life--;
    if (p.life <= 0) particles.splice(i, 1);
  }

  for (let i = floatingTexts.length - 1; i >= 0; i--) {
    const ft = floatingTexts[i];
    ft.y -= 1.2;
    ft.life--;
    if (ft.life <= 0) floatingTexts.splice(i, 1);
  }
}

function drawCharacter(entity, img, color, fallbackEmoji, label, isGhost) {
  ctx.save();
  if (isGhost) ctx.globalAlpha = 0.72;

  ctx.beginPath();
  ctx.arc(entity.x, entity.y + 5, entity.r, 0, Math.PI * 2);
  ctx.fillStyle = "rgba(201, 24, 74, 0.16)";
  ctx.fill();

  ctx.beginPath();
  ctx.arc(entity.x, entity.y, entity.r, 0, Math.PI * 2);
  ctx.fillStyle = "white";
  ctx.fill();
  ctx.lineWidth = 4;
  ctx.strokeStyle = color;
  ctx.stroke();

  if (img && img.complete && img.naturalWidth > 0) {
    ctx.save();
    ctx.beginPath();
    ctx.arc(entity.x, entity.y, entity.r - 2, 0, Math.PI * 2);
    ctx.clip();
    const aspect = img.naturalWidth / img.naturalHeight;
    let drawW = entity.r * 2;
    let drawH = entity.r * 2;
    if (aspect > 1) drawW = drawH * aspect;
    else drawH = drawW / aspect;
    ctx.drawImage(img, entity.x - drawW / 2, entity.y - drawH / 2, drawW, drawH);
    ctx.restore();
  } else {
    ctx.font = `${Math.round(entity.r * 1.05)}px Arial`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(fallbackEmoji, entity.x, entity.y + 2);
  }

  ctx.font = "bold 12.5px Trebuchet MS, sans-serif";
  const textW = ctx.measureText(label).width + 16;
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.roundRect(entity.x - textW / 2, entity.y + entity.r + 5, textW, 19, 9);
  ctx.fill();

  ctx.fillStyle = "white";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText(label, entity.x, entity.y + entity.r + 14.5);

  ctx.restore();
}

function drawSpeechBubble(x, y, r, text) {
  ctx.save();
  ctx.font = "bold 13px Trebuchet MS, sans-serif";
  const w = ctx.measureText(text).width + 18;
  const h = 26;
  let bx = Math.max(10, Math.min(canvas.width - w - 10, x - w / 2));
  let by = Math.max(8, y - r - 34);

  ctx.fillStyle = "white";
  ctx.strokeStyle = "#ff85a2";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.roundRect(bx, by, w, h, 12);
  ctx.fill();
  ctx.stroke();

  ctx.fillStyle = "#c9184a";
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  ctx.fillText(text, bx + w / 2, by + h / 2);
  ctx.restore();
}

function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  for (const h of bgHearts) {
    ctx.save();
    ctx.globalAlpha = h.alpha;
    ctx.font = `${h.size}px Arial`;
    ctx.fillText("💗", h.x, h.y);
    ctx.restore();
  }

  if (won) {
    const pulse = 76 + Math.sin(finalHugFrames * 0.2) * 8;
    ctx.save();
    ctx.beginPath();
    ctx.arc((gf.x + bf.x) / 2, (gf.y + bf.y) / 2, pulse, 0, Math.PI * 2);
    ctx.fillStyle = "rgba(255, 77, 109, 0.16)";
    ctx.fill();
    ctx.font = "36px Arial";
    ctx.textAlign = "center";
    ctx.fillText("💖", (gf.x + bf.x) / 2, (gf.y + bf.y) / 2 - 58);
    ctx.restore();
  }

  const curBfImg = bfImages.length > 0 ? bfImages[bfImgIndex] : null;
  const curGfImg = gfImages.length > 0 ? gfImages[gfImgIndex] : null;

  drawCharacter(bf, curBfImg, "#4dabf7", "🏃‍♂️", CFG.bfName, !won && invulnFrames > 0);
  drawCharacter(gf, curGfImg, "#ff4d6d", "👧", CFG.gfName, false);

  if (bf.speechTimer > 0 && !overlayShown) {
    drawSpeechBubble(bf.x, bf.y, bf.r, bf.speech);
  }

  for (const p of particles) {
    ctx.save();
    ctx.globalAlpha = Math.max(0, p.life / p.maxLife);
    ctx.font = `${p.size}px Arial`;
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(p.emoji, p.x, p.y);
    ctx.restore();
  }

  for (const ft of floatingTexts) {
    ctx.save();
    ctx.globalAlpha = Math.min(1, ft.life / 20);
    ctx.font = "bold 18px Trebuchet MS, sans-serif";
    ctx.fillStyle = "#c9184a";
    ctx.textAlign = "center";
    ctx.fillText(ft.text, ft.x, ft.y);
    ctx.restore();
  }
}

function loop() {
  update();
  draw();
  requestAnimationFrame(loop);
}

loop();
</script>
</body>
</html>
"""

html_code = html_template.replace("__CONFIG_JSON__", config_json)
components.html(html_code, height=650, scrolling=False)