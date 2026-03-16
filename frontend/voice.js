const input = document.getElementById("text-input")
const chat = document.getElementById("chat-log")
const historyBtn = document.getElementById("history-btn")
const panel = document.getElementById("chat-panel")
const robot = document.getElementById("face")

const sleepSound = document.getElementById("sleepSound")
const wakeSound = document.getElementById("wakeSound")

let sleeping = true
let speaking = false
let idleTimer = null

/* -------------------------
   HISTORY PANEL FIX
------------------------- */

historyBtn.addEventListener("click", () => {

panel.classList.toggle("open")

})


/* -------------------------
   IDLE TIMER (20s)
------------------------- */

function resetIdle(){

clearTimeout(idleTimer)

idleTimer = setTimeout(()=>{

sleep()

},20000000)

}


/* -------------------------
   WAKE
------------------------- */

function wake(){

if(!sleeping) return

sleeping=false

robot.classList.remove("sleep")

sleepSound.pause()
sleepSound.currentTime=0

wakeSound.play()

addAI("Hello Sanyam. I'm listening.")

resetIdle()

}


/* -------------------------
   SLEEP
------------------------- */

function sleep(){

sleeping=true

robot.classList.add("sleep")

sleepSound.currentTime=0
sleepSound.play()

speechSynthesis.cancel()

}


/* -------------------------
   CHAT DISPLAY
------------------------- */

function addUser(text){

chat.innerHTML += `<div class="user-msg">YOU: ${text}</div>`

chat.scrollTop = chat.scrollHeight

}

function addAI(text){

chat.innerHTML += `<div class="ai-msg">ORB: ${text}</div>`

chat.scrollTop = chat.scrollHeight

}


/* -------------------------
   FAST VOICE OUTPUT
------------------------- */

let voices=[]

function loadVoices(){

voices = speechSynthesis.getVoices()

}

speechSynthesis.onvoiceschanged = loadVoices

function speak(text){

const speech = new SpeechSynthesisUtterance(text)

/* FAST RESPONSE SETTINGS */

speech.rate = 1.2
speech.pitch = 0.9
speech.volume = 1

/* BEST MALE VOICE SEARCH */

let voice = voices.find(v =>
v.name.includes("David") ||
v.name.includes("Google UK English Male") ||
v.name.includes("Daniel")
)

if(voice){
speech.voice = voice
}

speech.lang="en-US"

speaking=true

speech.onend = ()=>{

speaking=false
resetIdle()

}

speechSynthesis.cancel()
speechSynthesis.speak(speech)

}


/* -------------------------
   HANDLE INPUT
------------------------- */

function handleInput(text){

resetIdle()

if(text.includes("hey buddy")){
wake()
return
}

if(text.includes("sleep")){
sleep()
return
}

if(text.includes("screenshot")){

addAI("Taking screenshot")

fetch("http://127.0.0.1:8000/screenshot",{method:"POST"})
.then(res=>res.json())
.then(data=>{
addAI(data.message)
})

return
}

if(sleeping) return

addUser(text)

fetch("http://127.0.0.1:8000/chat",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({message:text})

})
.then(res=>res.json())
.then(data=>{

addAI(data.reply)

speak(data.reply)

})

}


/* -------------------------
   TEXT INPUT
------------------------- */

input.addEventListener("keypress",(e)=>{

if(e.key==="Enter"){

let text = input.value.trim()

if(!text) return

input.value=""

handleInput(text)

}

})


/* -------------------------
   VOICE RECOGNITION
------------------------- */

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition

const recognition = new SpeechRecognition()

recognition.continuous = true
recognition.lang = "en-IN"

recognition.start()

recognition.onresult = (event)=>{

let text = event.results[event.results.length-1][0].transcript.toLowerCase()

console.log("heard:",text)

handleInput(text)

}

recognition.onend = ()=>{

setTimeout(()=>{

recognition.start()

},500)

}