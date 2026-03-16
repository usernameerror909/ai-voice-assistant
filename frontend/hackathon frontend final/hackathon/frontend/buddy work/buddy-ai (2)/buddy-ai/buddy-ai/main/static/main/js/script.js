function sendMessage(){

let message=document.getElementById("message").value;

fetch("/api/chat/",{

method:"POST",

body:JSON.stringify({

message:message

})

})

.then(res=>res.json())

.then(data=>{

let chatBox=document.getElementById("chat-box");

chatBox.innerHTML+="<p>You: "+message+"</p>";

chatBox.innerHTML+="<p>Buddy: "+data.response+"</p>";

});

}