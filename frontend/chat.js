async function sendChat(){

const message=document.getElementById("chatInput").value

const res = await fetch("http://localhost:8000/chat",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({message})
})

const data=await res.json()

document.getElementById("chatOutput").innerHTML=
"<p><b>Assistant:</b> "+data.reply+"</p>"

}