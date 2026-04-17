document.addEventListener("DOMContentLoaded", function() {
    const predictBtn = document.querySelector("button[type='submit']");
    if(predictBtn) {
        predictBtn.addEventListener("click", function() {
            alert("You clicked Predict! (Step 1 placeholder)");
        });
    }
});