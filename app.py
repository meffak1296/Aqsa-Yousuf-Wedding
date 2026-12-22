
import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path
import base64

st.set_page_config(
    page_title="Aqsa & Yousuf | Wedding Film",
    page_icon="💍",
    layout="wide"
)

# MUSIC FILE
music_path = Path(__file__).parent / "assets" / "music" / "wedding.mp3"

audio_source = ""

if music_path.is_file():
    audio_data = base64.b64encode(
        music_path.read_bytes()
    ).decode("utf-8")
    audio_source = "data:audio/mpeg;base64," + audio_data

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
* { box-sizing: border-box; }

body {
    margin: 0;
    background: #080808;
    color: white;
    font-family: Georgia, serif;
}

.film {
    width: 100%;
    height: 720px;
    position: relative;
    overflow: hidden;
    background:
      radial-gradient(ellipse at center, #342719, #100e0b 65%, #050505);
}

.scene {
    position: absolute;
    inset: 0;
    display: none;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 45px 18px 110px;
    overflow: hidden;
}

.scene.active {
    display: flex;
    animation: fadeIn 1.4s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: scale(1.035); }
    to { opacity: 1; transform: scale(1); }
}

.gold { color: #e6c47d; }

.eyebrow {
    color: #d4b474;
    letter-spacing: 5px;
    font-size: 12px;
    text-transform: uppercase;
}

h1 {
    font-size: clamp(36px, 7vw, 75px);
    color: #f0d59b;
    font-weight: normal;
    letter-spacing: 4px;
    margin: 20px 0;
}

h2 {
    color: #f0d9aa;
    font-weight: normal;
    letter-spacing: 3px;
    font-size: clamp(22px, 4vw, 38px);
}

p {
    color: #e0d6c6;
    line-height: 1.8;
    letter-spacing: 1px;
}

.rule {
    width: 180px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #d9b66e, transparent);
    margin: 20px auto;
}

.date {
    color: #e3c27c;
    letter-spacing: 4px;
    font-size: 14px;
}

.scene-label {
    position: absolute;
    top: 20px;
    right: 20px;
    color: #b99a60;
    font-size: 11px;
    letter-spacing: 3px;
}

/* CINEMATIC RAILWAY STATION */

.station {
    width: 100%;
    max-width: 850px;
    height: 300px;
    position: relative;
    margin: 15px auto;
    overflow: hidden;
    border-bottom: 7px solid #746047;
    background:
      linear-gradient(180deg, #101725 0%, #26303a 45%, #493b2b 100%);
}

.station:before {
    content: "";
    position: absolute;
    width: 100%;
    height: 8px;
    background: #d3a75c;
    top: 52px;
    box-shadow: 0 0 25px #ffcc75;
}

.platform {
    position: absolute;
    bottom: 0;
    width: 100%;
    height: 50px;
    background: repeating-linear-gradient(
      90deg, #605448 0 80px, #77634c 80px 160px
    );
}

.platform:after {
    content: "";
    position: absolute;
    top: 0;
    width: 100%;
    height: 5px;
    background: #d5b16d;
}

.station-name {
    position: absolute;
    top: 12px;
    left: 50%;
    transform: translateX(-50%);
    color: #f4d59b;
    letter-spacing: 5px;
    font-size: 12px;
    white-space: nowrap;
    text-shadow: 0 0 12px #f3bc65;
}

.train {
    position: absolute;
    bottom: 45px;
    left: -900px;
    display: flex;
    align-items: flex-end;
    height: 150px;
    animation: trainArrival 13s linear infinite;
}

@keyframes trainArrival {
    0% { left: -900px; }
    100% { left: 110%; }
}

.loco {
    position: relative;
    width: 165px;
    height: 112px;
    flex-shrink: 0;
    border-radius: 13px 25px 5px 5px;
    background: linear-gradient(160deg, #347b54, #123b2b 70%);
    border: 3px solid #bd995b;
}

.loco:before {
    content: "";
    position: absolute;
    width: 80px;
    height: 45px;
    top: 13px;
    left: 35px;
    border: 3px solid #d2ae6b;
    background: #b8c8c4;
    box-shadow: inset 0 0 18px #223e3c;
}

.loco:after {
    content: "";
    position: absolute;
    width: 30px;
    height: 30px;
    background: #fff2bb;
    border-radius: 50%;
    right: -8px;
    top: 50px;
    box-shadow: 0 0 25px 8px #ffd77a;
}

.coach {
    position: relative;
    width: 165px;
    height: 105px;
    flex-shrink: 0;
    margin-left: 5px;
    background: linear-gradient(180deg, #34855b, #17402f);
    border: 3px solid #c7a36b;
    border-bottom: 7px solid #a68b5d;
    border-radius: 8px 8px 3px 3px;
}

.windows {
    position: absolute;
    top: 15px;
    left: 10px;
    right: 10px;
    height: 35px;
    background: repeating-linear-gradient(
      90deg,
      #f7d99b 0 22px,
      #304b43 22px 29px
    );
    border: 2px solid #d5b67e;
    box-shadow: 0 0 15px #ffce78;
}

.coach:after, .loco .wheel {
    content: "";
    position: absolute;
    bottom: -17px;
    left: 30px;
    width: 23px;
    height: 23px;
    background: #171717;
    border: 3px solid #a88a5d;
    border-radius: 50%;
}

.coach .wheel2 {
    position: absolute;
    bottom: -17px;
    right: 30px;
    width: 23px;
    height: 23px;
    background: #171717;
    border: 3px solid #a88a5d;
    border-radius: 50%;
}

.light {
    position: absolute;
    width: 8px;
    height: 8px;
    top: 0;
    background: #ffdc8c;
    border-radius: 50%;
    box-shadow: 0 0 20px 5px #ffcf72;
}

/* AIRPLANE */

.sky {
    width: 100%;
    max-width: 750px;
    height: 190px;
    position: relative;
    overflow: hidden;
    background: linear-gradient(180deg, #101a31, #554438);
    border-radius: 8px;
    margin: 15px;
}

.airplane {
    position: absolute;
    left: -180px;
    top: 65px;
    font-size: 85px;
    animation: fly 9s ease-in-out infinite;
}

@keyframes fly {
    0% { left: -180px; top: 110px; }
    50% { top: 25px; }
    100% { left: 110%; top: 0; }
}

/* VENUE */

.venue {
    width: min(92%, 600px);
    padding: 30px 15px;
    border: 1px solid #bb995e;
    background: linear-gradient(135deg, #2b2116, #090909);
    box-shadow: 0 0 40px #bd98552a;
}

.controls {
    position: absolute;
    bottom: 20px;
    width: 100%;
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 9px;
    z-index: 10;
}

button {
    padding: 12px 17px;
    background: #15120e;
    border: 1px solid #b99a60;
    color: #ead5a9;
    font-size: 10px;
    letter-spacing: 1px;
    cursor: pointer;
}

button:hover {
    background: #d0ad70;
    color: #080808;
}

.footer {
    position: absolute;
    bottom: 6px;
    color: #a58a5d;
    font-size: 9px;
    letter-spacing: 3px;
}
</style>
</head>

<body>

<div class="film">

<!-- SCENE 1 -->
<div class="scene active" id="s0">
    <div class="eyebrow">A Beautiful Love Story Begins</div>
    <div class="rule"></div>
    <h1>AQSA <span class="gold">&</span><br>YOUSUF JAMAL</h1>
    <h2>Two Cities, One Love</h2>
    <div class="rule"></div>
    <p>Two hearts. Two cities.<br>One beautiful forever.</p>
    <div class="date">SAVE THE DATE</div>
    <p>08 JANUARY 2027 &nbsp; | &nbsp; 19 JANUARY 2027</p>
    <div class="footer">A CELEBRATION OF LOVE</div>
</div>

<!-- SCENE 2 -->
<div class="scene" id="s1">
    <div class="scene-label">01 / THE BARAAT JOURNEY</div>
    <div class="eyebrow">Karachi Railway Station</div>
    <h1>THE JOURNEY BEGINS</h1>
    <p>From the City of Lights<br>towards a beautiful new beginning.</p>

    <div class="station">
        <div class="station-name">KARACHI CANTT STATION</div>
        <div class="light" style="left:15%;"></div>
        <div class="light" style="left:80%;"></div>
        <div class="platform"></div>

        <div class="train">
            <div class="loco"></div>
            <div class="coach"><div class="windows"></div><div class="wheel2"></div></div>
            <div class="coach"><div class="windows"></div><div class="wheel2"></div></div>
            <div class="coach"><div class="windows"></div><div class="wheel2"></div></div>
            <div class="coach"><div class="windows"></div><div class="wheel2"></div></div>
        </div>
    </div>

    <h2>KARACHI <span class="gold">TO</span> LAHORE</h2>
    <div class="date">08 JANUARY 2027</div>
</div>

<!-- SCENE 3 -->
<div class="scene" id="s2">
    <div class="scene-label">02 / THE WEDDING</div>
    <div class="eyebrow">The City of Gardens Welcomes You</div>
    <h1>LAHORE</h1>
    <h2>A Celebration of Love</h2>
    <div class="rule"></div>
    <p>Where two families unite<br>and a beautiful forever begins.</p>
    <div class="venue">
        <div class="eyebrow">The Wedding Celebration</div>
        <h2>AQSA & YOUSUF JAMAL</h2>
        <div class="date">08 JANUARY 2027</div>
    </div>
    <p>One day. A lifetime of memories.</p>
</div>

<!-- SCENE 4 -->
<div class="scene" id="s3">
    <div class="scene-label">03 / THEIR JOURNEY TOGETHER</div>
    <div class="eyebrow">A New Chapter Begins</div>
    <h1>TOGETHER, HOMEWARD</h1>
    <div class="sky">
        <div class="airplane">✈</div>
    </div>
    <h2>LAHORE <span class="gold">TO</span> KARACHI</h2>
    <div class="rule"></div>
    <p>Two hearts. One destination.<br>A lifetime together.</p>
</div>

<!-- SCENE 5 -->
<div class="scene" id="s4">
    <div class="scene-label">04 / THE CITY OF QUAID</div>
    <div class="eyebrow">Welcome to Karachi</div>
    <h1>KARACHI</h1>
    <h2>The City of Quaid</h2>
    <div class="rule"></div>
    <p>A new home. A new chapter.<br>And countless memories to come.</p>
    <div class="date">THE CELEBRATION CONTINUES</div>
</div>

<!-- SCENE 6 -->
<div class="scene" id="s5">
    <div class="scene-label">05 / THE GRAND FINALE</div>
    <div class="eyebrow">The Wedding Celebration Continues</div>
    <h1>THE VALIMA</h1>
    <h2>An Evening of Elegance<br>& Celebration</h2>
    <div class="rule"></div>
    <p class="gold">KARACHI — THE CITY OF QUAID</p>

    <div class="venue">
        <div class="eyebrow">You Are Cordially Invited</div>
        <h2>FAYSAL MARQUEE</h2>
        <div class="rule"></div>
        <div class="date">19 JANUARY 2027</div>
    </div>

    <p>A Beautiful Beginning to Forever.</p>
    <h2>AQSA <span class="gold">&</span> YOUSUF JAMAL</h2>
    <div class="footer">WITH LOVE & BEST WISHES</div>
</div>

<div class="controls">
    <button onclick="previousScene()">PREVIOUS</button>
    <button onclick="startFilm()">PLAY WEDDING STORY</button>
    <button onclick="nextScene()">NEXT SCENE</button>
    <button onclick="toggleMusic()" id="musicBtn">MUSIC ON</button>
</div>

</div>

<audio id="music" src="__AUDIO__" loop></audio>

<script>
let current = 0;
const total = 6;
const audio = document.getElementById("music");

function showScene(n) {
    document.querySelectorAll(".scene").forEach(scene => {
        scene.classList.remove("active");
    });

    current = (n + total) % total;
    document.getElementById("s" + current).classList.add("active");
}

function nextScene() {
    showScene(current + 1);
}

function previousScene() {
    showScene(current - 1);
}

async function startFilm() {
    if (current === 0) {
        showScene(1);
    }

    try {
        await audio.play();
        document.getElementById("musicBtn").innerText = "MUSIC ON";
    } catch (error) {
        document.getElementById("musicBtn").innerText = "TAP MUSIC";
    }
}

async function toggleMusic() {
    if (audio.paused) {
        try {
            await audio.play();
            document.getElementById("musicBtn").innerText = "MUSIC ON";
        } catch (error) {
            document.getElementById("musicBtn").innerText = "TAP TO PLAY";
        }
    } else {
        audio.pause();
        document.getElementById("musicBtn").innerText = "MUSIC OFF";
    }
}
</script>

</body>
</html>
"""

html = html.replace("__AUDIO__", audio_source)

if not audio_source:
    st.error(
        "Music file nahi mili! "
        "Check: assets/music/wedding.mp3"
    )

components.html(
    html,
    height=730,
    scrolling=False
)

