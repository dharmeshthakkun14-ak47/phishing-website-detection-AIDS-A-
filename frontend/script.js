const button = document.getElementById("scanButton");
const input = document.getElementById("urlInput");
const result = document.getElementById("result");

button.addEventListener("click", async function () {

    let url = input.value.trim();

    result.className = "";

    if (url === "") {
        result.textContent = "Please enter a URL.";
        result.classList.add("error");
        return;
    }

    // Add https if protocol is missing
    if (!url.startsWith("http://") && !url.startsWith("https://")) {
        url = "https://" + url;
    }

    // Validate URL
    try {
        const website = new URL(url);

        if (website.protocol !== "http:" && website.protocol !== "https:") {
            throw new Error("Invalid URL");
        }

    } catch {
        result.textContent = "Invalid URL. Please enter a valid URL.";
        result.classList.add("error");
        return;
    }

    // Show scanning status
    result.textContent = "Scanning website...";
    button.disabled = true;
    button.textContent = "Scanning...";

    try {

        // Send URL to Flask backend
        const response = await fetch("/api/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                url: url
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed");
        }

        // Display actual ML prediction
        result.textContent = "ML Result: " + data.prediction;

        if (data.prediction === "Phishing") {
            result.classList.add("phishing");
        } else {
            result.classList.add("legitimate");
        }

    } catch (error) {

        result.textContent = "Error: " + error.message;
        result.classList.add("error");

    } finally {

        button.disabled = false;
        button.textContent = "Scan Website";

    }

});

// Press Enter to scan
input.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
        button.click();
    }
});