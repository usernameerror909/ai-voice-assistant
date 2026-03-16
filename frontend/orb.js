const toggle = document.getElementById("chat-toggle")
const panel = document.getElementById("chat-panel")

toggle.onclick = () => {

panel.classList.toggle("open")

}

function sleepMode(){
document.getElementById("sleep-text").style.opacity="1"
}

function wakeMode(){
document.getElementById("sleep-text").style.opacity="0"
}