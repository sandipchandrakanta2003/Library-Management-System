document.addEventListener("DOMContentLoaded",()=>{

    console.log("Library Management System Loaded");

    const searchInput=document.getElementById("searchInput");

    if(searchInput){

        searchInput.addEventListener("keyup",()=>{

            let filter=searchInput.value.toLowerCase();

            let rows=document.querySelectorAll("table tbody tr");

            rows.forEach(row=>{

                let text=row.textContent.toLowerCase();

                if(text.includes(filter)){
                    row.style.display="";
                }
                else{
                    row.style.display="none";
                }

            });

        });

    }

});

function showWelcome(){

    alert("Welcome to Library Management System");

}

function confirmDelete(){

    return confirm("Are you sure you want to delete this book?");

}

function currentTime(){

    let date=new Date();

    document.getElementById("clock").innerHTML=
    date.toLocaleDateString()+" "+
    date.toLocaleTimeString();

}

setInterval(currentTime,1000);