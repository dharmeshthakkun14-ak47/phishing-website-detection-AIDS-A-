const button = document.getElementById("scanButton");
const input = document.getElementById("urlInput");
const result = document.getElementById("result");

button.addEventListener("click", async function () {

    let url = input.value.trim();

    result.className = "";
    result.innerHTML = "";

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

        if (
            website.protocol !== "http:" &&
            website.protocol !== "https:"
        ) {
            throw new Error("Invalid URL");
        }

        if (!website.hostname.includes(".")) {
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

        // Clear previous result
        result.innerHTML = "";

        // Result container
        const resultBox = document.createElement("div");
        resultBox.className = "scan-result-box";

        // Prediction heading
        const heading = document.createElement("h3");
        heading.textContent = "ML Result: " + data.prediction;
        resultBox.appendChild(heading);

        if (data.prediction === "Phishing") {
            result.classList.add("phishing");
        } else {
            result.classList.add("legitimate");
        }

        // Reasoning section
        const reasoningTitle = document.createElement("h4");
        reasoningTitle.textContent = "Why was this result given?";
        resultBox.appendChild(reasoningTitle);

        const reasonsList = document.createElement("ul");

        if (data.reasons && data.reasons.length > 0) {

            data.reasons.forEach(function (reason) {

                const item = document.createElement("li");
                item.textContent = reason;

                reasonsList.appendChild(item);

            });

        } else {

            const item = document.createElement("li");
            item.textContent = "No additional reasoning available.";
            reasonsList.appendChild(item);

        }

        resultBox.appendChild(reasonsList);

        // Recommendation section
        const recommendationTitle = document.createElement("h4");
        recommendationTitle.textContent = "Recommendation";
        resultBox.appendChild(recommendationTitle);

        const recommendation = document.createElement("p");
        recommendation.textContent = data.recommendation || "Please verify the website before sharing personal information.";

        resultBox.appendChild(recommendation);

        // Add everything to result
        result.appendChild(resultBox);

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