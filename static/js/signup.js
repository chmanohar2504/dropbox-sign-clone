/* ==========================================================================
   Start a 30-Day Free Trial — Sign-Up Portal Interactions (Vanilla JS)
   ========================================================================== */

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("trialSignupForm");
  const banner = document.getElementById("signupBanner");
  const dropboxBtn = document.getElementById("dropboxSignupBtn");
  const googleBtn = document.getElementById("googleSignupBtn");
  const toggleLoginOptions = document.getElementById("toggleLoginOptions");
  const moreLoginOptions = document.getElementById("moreLoginOptions");

  const emailInput = document.getElementById("signupEmail");
  const firstNameInput = document.getElementById("signupFirstName");
  const surnameInput = document.getElementById("signupSurname");

  const errEmail = document.getElementById("errSignupEmail");
  const errFirstName = document.getElementById("errSignupFirstName");
  const errSurname = document.getElementById("errSignupSurname");

  const showBanner = (message, type = "info") => {
    if (!banner) return;
    banner.className = `signup-banner is-${type}`;
    banner.textContent = message;
    banner.hidden = false;
    banner.scrollIntoView({ behavior: "smooth", block: "nearest" });
  };

  const clearErrors = () => {
    [
      [emailInput, errEmail],
      [firstNameInput, errFirstName],
      [surnameInput, errSurname],
    ].forEach(([input, err]) => {
      if (input) input.classList.remove("is-invalid");
      if (err) err.textContent = "";
    });
  };

  dropboxBtn?.addEventListener("click", () => {
    showBanner(
      "Dropbox OAuth sign-up is simulated in this internship demo. Please use the email form below to save your 30-day trial sign-up.",
      "info"
    );
  });

  googleBtn?.addEventListener("click", () => {
    showBanner(
      "Google OAuth sign-up is simulated in this internship demo. Please use the email form below to save your 30-day trial sign-up.",
      "info"
    );
  });

  toggleLoginOptions?.addEventListener("click", () => {
    if (!moreLoginOptions) return;
    const isOpen = !moreLoginOptions.hidden;
    moreLoginOptions.hidden = isOpen;
    toggleLoginOptions.setAttribute("aria-expanded", String(!isOpen));
  });

  document.querySelectorAll(".mini-option-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const option = btn.getAttribute("data-option") || "Selected";
      showBanner(`${option} authentication is simulated for this internship demo.`, "info");
    });
  });

  [
    [emailInput, errEmail],
    [firstNameInput, errFirstName],
    [surnameInput, errSurname],
  ].forEach(([input, err]) => {
    input?.addEventListener("input", () => {
      input.classList.remove("is-invalid");
      if (err) err.textContent = "";
    });
  });

  form?.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();

    const email = (emailInput?.value || "").trim();
    const firstName = (firstNameInput?.value || "").trim();
    const surname = (surnameInput?.value || "").trim();

    let hasError = false;

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      if (errEmail) errEmail.textContent = "Please enter a valid email address.";
      emailInput?.classList.add("is-invalid");
      hasError = true;
    }

    if (firstName.length < 2) {
      if (errFirstName) errFirstName.textContent = "First Name is required.";
      firstNameInput?.classList.add("is-invalid");
      hasError = true;
    }

    if (surname.length < 2) {
      if (errSurname) errSurname.textContent = "Surname is required.";
      surnameInput?.classList.add("is-invalid");
      hasError = true;
    }

    if (hasError) {
      showBanner("Please fill in all required fields correctly.", "error");
      return;
    }

    const submitBtn = form.querySelector('button[type="submit"]');
    if (submitBtn) submitBtn.disabled = true;

    try {
      const formData = new FormData(form);
      const csrfToken = formData.get("csrfmiddlewaretoken");

      const response = await fetch(form.action, {
        method: "POST",
        body: formData,
        headers: {
          "X-Requested-With": "XMLHttpRequest",
          Accept: "application/json",
          "X-CSRFToken": csrfToken ? String(csrfToken) : "",
        },
      });

      const payload = await response.json();

      if (response.ok && payload.success) {
        showBanner(payload.message, "success");
        form.reset();
        return;
      }

      if (payload.errors) {
        if (payload.errors.email?.length && errEmail) {
          errEmail.textContent = payload.errors.email[0];
          emailInput?.classList.add("is-invalid");
        }
        if (payload.errors.first_name?.length && errFirstName) {
          errFirstName.textContent = payload.errors.first_name[0];
          firstNameInput?.classList.add("is-invalid");
        }
        if (payload.errors.surname?.length && errSurname) {
          errSurname.textContent = payload.errors.surname[0];
          surnameInput?.classList.add("is-invalid");
        }
      }
      showBanner(payload.message || "Please fill in all required fields correctly.", "error");
    } catch (error) {
      showBanner("A network error occurred. Please try again.", "error");
    } finally {
      if (submitBtn) submitBtn.disabled = false;
    }
  });
});
