const button = document.getElementById("scanButton");
const input = document.getElementById("urlInput");
const result = document.getElementById("result");

button.addEventListener("click", function () {

    const url = input.value.trim();

    result.className = "";

    if (url === "") {
        result.textContent = "Please enter a URL.";
        result.classList.add("error");
        return;
    }

    try {
        const website = new URL(url);

        if (website.protocol !== "http:" && website.protocol !== "https:") {
            result.textContent = "Please enter a valid URL.";
            result.classList.add("error");
            return;
        }

        result.textContent = "Scanning...";
        button.disabled = true;
        button.textContent = "Scanning...";

        setTimeout(function () {

            const label = Math.random() < 0.5 ? "Legitimate" : "Phishing";

            result.textContent = "Simulated Result: " + label;

            if (label === "Phishing") {
                result.classList.add("phishing");
            } else {
                result.classList.add("legitimate");
            }

            button.disabled = false;
            button.textContent = "Scan Website";

        }, 1500);

    } catch {
        result.textContent = "Invalid URL. Please enter a valid URL.";
        result.classList.add("error");
    }

});input.addEventListener("keypress", function (event) {
    if (event.key === "Enter") {
        button.click();
    }
});