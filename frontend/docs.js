/* ============================================================
   TOXICHINGLISH API
   docs.js
   Part 1
============================================================ */

/*==============================
BASE URL COPY
==============================*/

const baseCopy = document.querySelector(".base-url i");

if (baseCopy) {

    baseCopy.addEventListener("click", () => {

        navigator.clipboard.writeText(
            "https://toxic-hinglish.onrender.com"
        );

        baseCopy.className = "ri-check-line";

        setTimeout(() => {

            baseCopy.className = "ri-file-copy-line";

        }, 1500);

    });

}


/*==============================
NAVBAR BLUR
==============================*/

const navbar = document.querySelector(".navbar");

window.addEventListener("scroll", () => {

    if (!navbar) return;

    if (window.scrollY > 20) {

        navbar.style.background =
            "rgba(4,8,22,.82)";

    } else {

        navbar.style.background =
            "rgba(4,8,22,.45)";

    }

});


/*==============================
PARTICLES
==============================*/

const canvas = document.getElementById("particles");

if (canvas) {

    const ctx = canvas.getContext("2d");

    canvas.width = window.innerWidth;

    canvas.height = window.innerHeight;

    let particles = [];

    for (let i = 0; i < 90; i++) {

        particles.push({

            x: Math.random() * canvas.width,

            y: Math.random() * canvas.height,

            r: Math.random() * 2 + 1,

            dx: (Math.random() - .5) * .4,

            dy: (Math.random() - .5) * .4

        });

    }

    function drawParticles() {

        ctx.clearRect(

            0,

            0,

            canvas.width,

            canvas.height

        );

        ctx.fillStyle =

            "rgba(139,92,246,.6)";

        particles.forEach(p => {

            ctx.beginPath();

            ctx.arc(

                p.x,

                p.y,

                p.r,

                0,

                Math.PI * 2

            );

            ctx.fill();

            p.x += p.dx;

            p.y += p.dy;

            if (

                p.x < 0 ||

                p.x > canvas.width

            ) p.dx *= -1;

            if (

                p.y < 0 ||

                p.y > canvas.height

            ) p.dy *= -1;

        });

        requestAnimationFrame(drawParticles);

    }

    drawParticles();

    window.addEventListener("resize", () => {

        canvas.width = window.innerWidth;

        canvas.height = window.innerHeight;

    });

}


/*==============================
CURSOR GLOW
==============================*/

const cursor = document.querySelector(".cursor");

if (cursor) {

    window.addEventListener(

        "mousemove",

        (e) => {

            cursor.style.left =

                e.clientX + "px";

            cursor.style.top =

                e.clientY + "px";

        }

    );

}


/*==============================
REVEAL ANIMATION
==============================*/

const observer =

new IntersectionObserver(entries => {

    entries.forEach(entry => {

        if (entry.isIntersecting) {

            entry.target.style.opacity = "1";

            entry.target.style.transform =

                "translateY(0px)";

        }

    });

});

document.querySelectorAll(

".feature-card,.metric-card,.endpoint-card"

).forEach(card => {

    card.style.opacity = "0";

    card.style.transform =

        "translateY(60px)";

    card.style.transition =

        ".7s";

    observer.observe(card);

});


/*==============================
COPY ENDPOINT BUTTONS
==============================*/

document.querySelectorAll(

".copy-endpoint"

).forEach(button => {

    button.addEventListener(

        "click",

        () => {

            navigator.clipboard.writeText(

                "https://toxic-hinglish.onrender.com"

                +

                button.dataset.copy

            );

            button.innerHTML =

                "Copied ✔";

            setTimeout(() => {

                button.innerHTML =

                    "Copy Endpoint";

            }, 1500);

        }

    );

});

/* ============================================================
   CODE EXAMPLES
============================================================ */

const snippets = {

python: `import requests

url = "https://toxic-hinglish.onrender.com/predict"

payload = {
    "text":"Tu bahut acha hai"
}

response = requests.post(url, json=payload)

print(response.json())`,


javascript: `fetch("https://toxic-hinglish.onrender.com/predict",{

    method:"POST",

    headers:{
        "Content-Type":"application/json"
    },

    body:JSON.stringify({
        text:"Tu bahut acha hai"
    })

})

.then(res=>res.json())
.then(data=>console.log(data));`,


curl: `curl -X POST https://toxic-hinglish.onrender.com/predict \
-H "Content-Type: application/json" \
-d '{"text":"Tu bahut acha hai"}'`,


response: `{
    "prediction":"NON-TOXIC",
    "toxicity_score":0.082,
    "confidence":91.80
}`

};


const tabs = document.querySelectorAll(".tab");
const codeBlock = document.querySelector("#codeBlock code");
const codeTitle = document.getElementById("codeTitle");
const copyCodeBtn = document.getElementById("copyCode");


function loadSnippet(language){

    if(!codeBlock) return;

    codeBlock.textContent = snippets[language];

    codeTitle.innerText =
        language.charAt(0).toUpperCase() +
        language.slice(1) +
        " Example";

}


if(tabs.length){

    loadSnippet("python");

    tabs.forEach(tab=>{

        tab.addEventListener("click",()=>{

            tabs.forEach(t=>t.classList.remove("active"));

            tab.classList.add("active");

            loadSnippet(tab.dataset.tab);

        });

    });

}


if(copyCodeBtn){

    copyCodeBtn.addEventListener("click",()=>{

        navigator.clipboard.writeText(codeBlock.textContent);

        copyCodeBtn.innerHTML="Copied ✔";

        setTimeout(()=>{

            copyCodeBtn.innerHTML=
            '<i class="ri-file-copy-line"></i> Copy';

        },1500);

    });

}



/* ============================================================
   PLAYGROUND
============================================================ */

const predictBtn =
document.getElementById("predictBtn");

if(predictBtn){

predictBtn.addEventListener("click",async()=>{

const text =
document.getElementById("playInput").value.trim();

if(text===""){

alert("Please enter a comment.");

return;

}

predictBtn.innerHTML=
'<i class="ri-loader-4-line"></i> Analyzing...';

predictBtn.disabled=true;

try{

const response = await fetch(

"https://toxic-hinglish.onrender.com/predict",

{

method:"POST",

headers:{

"Content-Type":"application/json"

},

body:JSON.stringify({

text:text

})

}

);

const data = await response.json();

document.getElementById("predictionBox").style.display="block";

document.getElementById("playPrediction").innerHTML=
data.prediction;

document.getElementById("confidenceFill").style.width=
data.confidence+"%";

document.getElementById("confidenceValue").innerHTML=
data.confidence.toFixed(2)+"%";

if(data.prediction==="TOXIC"){

document.getElementById("playPrediction").style.color="#ef4444";

document.getElementById("confidenceFill").style.background=
"linear-gradient(90deg,#ef4444,#f97316)";

}

else{

document.getElementById("playPrediction").style.color="#22c55e";

document.getElementById("confidenceFill").style.background=
"linear-gradient(90deg,#22c55e,#14b8a6)";

}

}

catch(err){

console.error(err);

alert("Unable to connect to API.");

}

predictBtn.disabled=false;

predictBtn.innerHTML=
'<i class="ri-send-plane-fill"></i> Analyze Comment';

});

}



/* ============================================================
   SCROLL PROGRESS BAR
============================================================ */

const progressBar =
document.getElementById("progressBar");

window.addEventListener("scroll",()=>{

if(!progressBar) return;

const total =
document.documentElement.scrollHeight-
window.innerHeight;

const progress =
(window.scrollY/total)*100;

progressBar.style.width=
progress+"%";

});

/* ============================================================
   PART 3 - PREMIUM EFFECTS
============================================================ */

/*==============================
COUNT UP ANIMATION
==============================*/

const statObserver = new IntersectionObserver((entries)=>{

    entries.forEach(entry=>{

        if(!entry.isIntersecting) return;

        const element = entry.target;

        if(element.dataset.done) return;

        element.dataset.done = "true";

        const finalText = element.innerText;

        const number = parseFloat(finalText);

        if(isNaN(number)) return;

        let current = 0;

        const increment = number/80;

        function update(){

            current += increment;

            if(current < number){

                if(finalText.includes("%")){

                    element.innerText = current.toFixed(1)+"%";

                }else{

                    element.innerText = Math.floor(current);

                }

                requestAnimationFrame(update);

            }else{

                element.innerText = finalText;

            }

        }

        update();

    });

});

document.querySelectorAll(".stat h2,.metric-card h1").forEach(el=>{

    statObserver.observe(el);

});


/*==============================
SECTION REVEAL
==============================*/

const revealElements=document.querySelectorAll(

".features,.endpoint-section,.code-section,.architecture,.dashboard,.playground"

);

const revealObserver=new IntersectionObserver((entries)=>{

entries.forEach(entry=>{

if(entry.isIntersecting){

entry.target.animate([

{

opacity:0,

transform:"translateY(80px)"

},

{

opacity:1,

transform:"translateY(0)"

}

],{

duration:900,

fill:"forwards",

easing:"ease"

});

}

});

});

revealElements.forEach(section=>{

revealObserver.observe(section);

});


/*==============================
RIPPLE BUTTON EFFECT
==============================*/

document.querySelectorAll("button").forEach(button=>{

button.addEventListener("click",function(e){

const circle=document.createElement("span");

const size=Math.max(

this.clientWidth,

this.clientHeight

);

circle.style.width=size+"px";

circle.style.height=size+"px";

circle.style.position="absolute";

circle.style.borderRadius="50%";

circle.style.background="rgba(255,255,255,.35)";

circle.style.left=

e.offsetX-size/2+"px";

circle.style.top=

e.offsetY-size/2+"px";

circle.style.transform="scale(0)";

circle.style.pointerEvents="none";

circle.style.transition=".6s";

this.appendChild(circle);

requestAnimationFrame(()=>{

circle.style.transform="scale(4)";

circle.style.opacity="0";

});

setTimeout(()=>{

circle.remove();

},600);

});

});


/*==============================
FLOATING CARDS
==============================*/

document.querySelectorAll(

".feature-card,.metric-card,.endpoint-card"

).forEach((card,index)=>{

card.animate(

[

{

transform:"translateY(0px)"

},

{

transform:"translateY(-8px)"

},

{

transform:"translateY(0px)"

}

],

{

duration:4500+index*300,

iterations:Infinity,

easing:"ease-in-out"

}

);

});


/*==============================
SMOOTH SCROLL
==============================*/

document.querySelectorAll('a[href^="#"]').forEach(anchor=>{

anchor.addEventListener("click",function(e){

const target=document.querySelector(

this.getAttribute("href")

);

if(target){

e.preventDefault();

target.scrollIntoView({

behavior:"smooth",

block:"start"

});

}

});

});


/*==============================
ACTIVE SIDEBAR LINK
==============================*/

const sections=document.querySelectorAll("section");

const navLinks=document.querySelectorAll(".sidebar a");

window.addEventListener("scroll",()=>{

let current="";

sections.forEach(section=>{

const top=section.offsetTop-120;

if(pageYOffset>=top){

current=section.getAttribute("id");

}

});

navLinks.forEach(link=>{

link.classList.remove("active");

if(

link.getAttribute("href")==="#"+current

){

link.classList.add("active");

}

});

});


/*==============================
HERO TITLE TYPING EFFECT
==============================*/

const heroTitle=document.querySelector(".hero h1");

if(heroTitle){

heroTitle.animate(

[

{

opacity:0,

transform:"translateY(40px)"

},

{

opacity:1,

transform:"translateY(0)"

}

],

{

duration:1200,

fill:"forwards"

}

);

}


/*==============================
PAGE LOADED
==============================*/

window.addEventListener("load",()=>{

document.body.classList.add("loaded");

console.log("✅ ToxicHinglish Docs Loaded");

});

/*==================================

TYPING ANIMATION

==================================*/

const typingElement = document.getElementById("typingText");

if(typingElement){

const text = "Toxie-Shield";

let index = 0;

typingElement.innerHTML =
'<span class="cursor-blink"></span>';

function type(){

if(index <= text.length){

typingElement.innerHTML =

text.substring(0,index)

+

'<span class="cursor-blink"></span>';

index++;

setTimeout(type,120);

}

else{

setTimeout(()=>{

typingElement.innerHTML=text;

},1200);

}

}

type();

}