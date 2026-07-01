async function predictComment() {

    // Get comment from textarea
    const comment = document.getElementById("comment").value.trim();

    if(comment === ""){

        alert("Please enter a comment.");

        return;

    }

    // Show loading animation
    document.getElementById("loading").classList.remove("d-none");

    document.getElementById("result").classList.add("d-none");

    try{

        const response = await fetch("https://toxic-hinglish.onrender.com/predict",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                text:comment
            })

        });

        const data = await response.json();

        // Hide loading
        document.getElementById("loading").classList.add("d-none");

        // Show result
        document.getElementById("result").classList.remove("d-none");

        document.getElementById("prediction").innerHTML = data.prediction;

        document.getElementById("score").innerHTML =
        data.toxicity_score.toFixed(4);

        let confidence = data.confidence;

        document.getElementById("confidenceBar").style.width =
        confidence + "%";

        document.getElementById("confidenceBar").innerHTML =
        confidence.toFixed(2) + "%";

        // Color according to prediction

        if(data.prediction==="TOXIC"){

            document.getElementById("prediction").style.color="red";

            document.getElementById("confidenceBar").className =
            "progress-bar bg-danger";

        }

        else{

            document.getElementById("prediction").style.color="green";

            document.getElementById("confidenceBar").className =
            "progress-bar bg-success";

        }

    }

    catch(error){

        document.getElementById("loading").classList.add("d-none");

        alert("Unable to connect to API");

        console.log(error);

    }

}