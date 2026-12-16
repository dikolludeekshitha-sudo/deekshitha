async function checkRisk() {

    let speed = document.getElementById("speed").value;
    let weather = document.getElementById("weather").value;
    let time = document.getElementById("time").value;

    let result = document.getElementById("result");

    if (speed === "" || !Number.isFinite(Number(speed)) ||
        Number(speed) < 0) {
        result.innerHTML = "Please enter a valid speed.";
        return;
    }

    result.innerHTML = "Checking risk...";

    try {
        let response = await fetch("/api/risk", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                speed: Number(speed),
                weather: weather,
                time: time
            })
        });

        let data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        result.innerHTML =
            "<h3>" + data.risk + "</h3>" +
            "<p>" + data.advice + "</p>";

    } catch (error) {
        result.innerHTML = "Error: " + error.message;
    }
}