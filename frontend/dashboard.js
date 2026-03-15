async function loadAppointments(){

const token=localStorage.getItem("token")

const res=await fetch(
"http://localhost:8000/appointments?token="+token
)

const data=await res.json()

const table=document.getElementById("table")

data.forEach(a=>{

table.innerHTML+=`
<tr>
<td>${a.name}</td>
<td>${a.phone}</td>
<td>${a.problem}</td>
<td>${a.date}</td>
<td>${a.time}</td>
<td>${a.status}</td>
</tr>
`

})

}

loadAppointments()