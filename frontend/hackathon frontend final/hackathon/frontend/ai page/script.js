const videoA = document.getElementById("videoA")
const videoB = document.getElementById("videoB")

const subtitle = document.getElementById("subtitle")
const history = document.getElementById("history")
const historyPanel = document.getElementById("historyPanel")

const subtitleToggle = document.getElementById("subtitleToggle")
const historyToggle = document.getElementById("historyToggle")

let activeVideo="A"
let sleeping=false

let inactivityTimer
const INACTIVITY_TIME = 20000


function play(video,loop=false){

let current
let next

if(activeVideo==="A"){
current=videoA
next=videoB
}else{
current=videoB
next=videoA
}

next.src="videos/"+video
next.loop=loop

next.onloadeddata=()=>{

next.style.display="block"
current.style.display="none"

next.play()

activeVideo = activeVideo==="A" ? "B":"A"

}

}


/* STATES */

function idle(){

sleeping=false

play("idle.mp4",true)

startSleepTimer()

}

function goingToSleep(){

play("goingtosleep.mp4")

setTimeout(()=>{

sleep()

},2000)

}

function sleep(){

sleeping=true

play("sleeping.mp4",true)

}

function wake(){

sleeping=false

play("wake.mp4")

setTimeout(()=>{

idle()

},2000)

}


/* SLEEP TIMER */

function startSleepTimer(){

clearTimeout(inactivityTimer)

inactivityTimer=setTimeout(()=>{

if(!sleeping){

goingToSleep()

}

},INACTIVITY_TIME)

}


/* RESET TIMER ON ACTIVITY */

document.addEventListener("mousemove",startSleepTimer)
document.addEventListener("click",startSleepTimer)
document.addEventListener("keydown",startSleepTimer)


/* WAKE */

document.addEventListener("click",()=>{

if(sleeping){

wake()

}

})


/* HISTORY */

function addHistory(text){

history.innerHTML+="<div>"+text+"</div>"

history.scrollTop = history.scrollHeight

}

historyToggle.onclick=()=>{

historyPanel.classList.toggle("open")

}


/* SUBTITLE */

function typeSubtitle(text){

if(!subtitleToggle.checked) return

subtitle.innerText=""

let i=0

const typing=setInterval(()=>{

subtitle.innerText+=text[i]

i++

if(i>=text.length){

clearInterval(typing)

}

},25)

}
subtitleToggle.addEventListener("change",()=>{
    if(subtitleToggle.checked){
        subtitle.style.display="block"
        subtitle.classList.add('show')
    } else {
        subtitle.style.display="none"
        subtitle.classList.remove('show')
    }
})

// Keep subtitle visible for short time
let subtitleTimeout
function showSubtitle(text){
    if(!subtitleToggle.checked) return
    subtitle.style.display = "block"
    subtitle.classList.add('show')
    subtitle.innerText = text
    clearTimeout(subtitleTimeout)
    subtitleTimeout = setTimeout(()=>{
        subtitle.classList.remove('show')
        subtitle.style.display = "none"
    }, 500)
}

function typeSubtitle(text){
    if(!subtitleToggle.checked) return
    subtitle.innerText = ""
    subtitle.style.display = "block"
    subtitle.classList.add('show')
    let i=0
    const typing = setInterval(()=>{
        subtitle.innerText += text[i]
        i++
        if(i>=text.length){
            clearInterval(typing)
            clearTimeout(subtitleTimeout)
            subtitleTimeout = setTimeout(()=>{
                subtitle.classList.remove('show')
                subtitle.style.display = "none"
            }, 500)
        }
    },25)
}


/* SPEECH SYNTHESIS (TTS) */

let voices = []

function loadVoices(){
  voices = speechSynthesis.getVoices()
}

speechSynthesis.onvoiceschanged = loadVoices

function speak(text){
  const speech = new SpeechSynthesisUtterance(text)
  
  speech.rate = 1.2
  speech.pitch = 0.9
  speech.volume = 1

  let voice = voices.find(v => 
    v.name.includes("David") || 
    v.name.includes("Google UK English Male") ||
    v.name.includes("Daniel")
  )

  if(voice){
    speech.voice = voice
  }

  speech.lang = "en-US"

  speech.onend = ()=>{
    idle()
  }

  speechSynthesis.cancel()
  speechSynthesis.speak(speech)
}


/* SPEECH RECOGNITION (STT) */

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition
const recognition = new SpeechRecognition()

recognition.continuous = true
recognition.lang = "en-US"

recognition.onresult = (event)=>{
  let text = event.results[event.results.length-1][0].transcript.toLowerCase()

  // Simplified trigger logic - we can start if it hears anything useful, but let's stick to 'hello' or let's just trigger on 'buddy'
  if(text.includes("orb") || text.includes("buddy") || text.includes("hello") || text.includes("hey")){
     if(sleeping) wake();
     assistant(text)
  } else if (!sleeping && text.length > 2) {
     assistant(text)
  }
}

recognition.start()

recognition.onend = ()=>{
  setTimeout(()=>{
    recognition.start()
  }, 500)
}


function assistant(input){
  if(sleeping) return;

  addHistory("You: "+input)
  
  if(input.includes("screenshot")){
    play("thinking.mp4")
    fetch("http://127.0.0.1:8000/screenshot",{method:"POST"})
    .then(res=>res.json())
    .then(data=>{
      const response = data.message || "Screenshot taken."
      addHistory("AI: "+response)
      typeSubtitle(response)
      play("talking.mp4")
      speak(response)
    })
    .catch(err => {
      console.error(err)
      const response = "Could not take screenshot."
      addHistory("AI: "+response)
      typeSubtitle(response)
      play("talking.mp4")
      speak(response)
    })
    return;
  }

  play("thinking.mp4")

  fetch("http://127.0.0.1:8000/chat",{
    method:"POST",
    headers:{
      "Content-Type":"application/json"
    },
    body: JSON.stringify({message:input})
  })
  .then(res=>res.json())
  .then(data=>{
    const response = data.reply || "Sorry, I didn't get that."
    
    addHistory("AI: "+response)
    typeSubtitle(response)
    play("talking.mp4")
    speak(response)
  })
  .catch(err => {
    console.error(err);
    const response = "Backend is offline."
    addHistory("AI: "+response)
    typeSubtitle(response)
    play("talking.mp4")
    speak(response)
  })
}

/* START */
idle()