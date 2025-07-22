document.addEventListener("DOMContentLoaded", function () {
    const consentBanner = document.getElementById("cookie-consent-banner");
    const acceptButton = document.getElementById("cookie-accept-btn");

    if (!localStorage.getItem("cookie_consent")) {
        consentBanner.style.display = "flex";
    }

    acceptButton.addEventListener("click", function () {
        localStorage.setItem("cookie_consent", "true");
        consentBanner.style.display = "none";
    });
});