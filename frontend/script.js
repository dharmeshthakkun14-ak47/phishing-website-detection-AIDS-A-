const button = document.getElementById("scanButton");
const input = document.getElementById("urlInput");
const result = document.getElementById("result");

button.addEventListener("click", function () {
    if (input.value.trim() === "") {
        result.textContent = "Enter a URL first.";
    } else {
        const label = Math.random() < 0.5 ? "Legitimate" : "Phishing";
        result.textContent = "Simulated result: " + label;
    }
});