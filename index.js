// Form check karne ka asaan student function
function validateFormInputs(event) {
    var checkName = document.getElementById("username").value;
    var checkEmail = document.getElementById("useremail").value;

    // Agar naam likhna bhool jaye
    if (checkName.trim() == "") {
        alert("Please write your name first!");
        event.preventDefault(); 
        return false;
    }

    // Agar email likhna bhool jaye
    if (checkEmail.trim() == "") {
        alert("Please write your email address!");
        event.preventDefault(); 
        return false;
    }

    alert("Submitting data to our Python Backend Server!");
    return true;
}

// Page load hote hi event listener laga rahe hain
window.onload = function() {
    var formObject = document.getElementById("sub-form");
    if (formObject) {
        formObject.addEventListener("submit", validateFormInputs);
    }
};