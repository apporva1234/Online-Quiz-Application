// Registration
document.getElementById("registerForm")?.addEventListener("submit", function(event) {

    event.preventDefault();

    let name = document.getElementById("name").value;
    let email = document.getElementById("email").value;

    alert("Registration Successful! Welcome " + name);

    window.location.href = "login.html";
});


// Login
document.getElementById("loginForm")?.addEventListener("submit", function(event) {

    event.preventDefault();

    let email = document.getElementById("loginEmail").value;
    let password = document.getElementById("loginPassword").value;

    if (email === "admin@gmail.com" && password === "admin123") {

        alert("Login Successful!");

        window.location.href = "subjects.html";

    } else {

        alert("Invalid Email or Password!");

    }
});


// Subject Selection
function startSubject(subject) {

    window.location.href = "quiz.html?subject=" + encodeURIComponent(subject);

}


// Display Subject Name
let params = new URLSearchParams(window.location.search);

let subject = params.get("subject");

let subjectHeading = document.getElementById("subjectName");

if (subjectHeading) {
    subjectHeading.innerHTML = subject + " Quiz";
}


// Quiz Questions
document.getElementById("quizForm")?.addEventListener("submit", function(event) {

    event.preventDefault();

    let score = 0;

    let answer1 = document.querySelector('input[name="q1"]:checked');
    let answer2 = document.querySelector('input[name="q2"]:checked');

    if (answer1 && answer1.value === "Guido van Rossum") {
        score++;
    }

    if (answer2 && answer2.value === "#") {
        score++;
    }

    window.location.href = "result.html?score=" + score;

});


// Result Page
let resultParams = new URLSearchParams(window.location.search);

let finalScore = resultParams.get("score");

let scoreElement = document.getElementById("score");

if (scoreElement && finalScore !== null) {

    scoreElement.innerHTML = "Your Score: " + finalScore + " / 2";

    document.getElementById("message").innerHTML =
        "Thank you for participating!";

}


// Go Home
function goHome() {

    window.location.href = "index.html";

}