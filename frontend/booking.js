async function book(){

const data={
name:document.getElementById("name").value,
phone:document.getElementById("phone").value,
problem:document.getElementById("problem").value,
date:document.getElementById("date").value,
time:document.getElementById("time").value
}

const res = await fetch("http://localhost:8000/book",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify(data)
})

const result = await res.json()

alert(result.message || result.detail)

}