/* ==========================================================================
   Dropbox Sign Inspired Homepage Interactions (Vanilla JavaScript)
   ========================================================================== */

document.addEventListener("DOMContentLoaded", () => {
  /* ----------------------------------------------------------------------
     1. Navigation Dropdowns & Mobile Drawer
     ---------------------------------------------------------------------- */
  const dropdownItems = document.querySelectorAll(".has-dropdown");

  dropdownItems.forEach((item) => {
    const toggle = item.querySelector(".nav-dropdown-toggle");
    if (!toggle) return;

    toggle.addEventListener("click", (event) => {
      event.stopPropagation();
      const willOpen = !item.classList.contains("open");
      dropdownItems.forEach((other) => {
        other.classList.remove("open");
        other.querySelector(".nav-dropdown-toggle")?.setAttribute("aria-expanded", "false");
      });
      if (willOpen) {
        item.classList.add("open");
        toggle.setAttribute("aria-expanded", "true");
      }
    });
  });

  document.addEventListener("click", () => {
    dropdownItems.forEach((item) => {
      item.classList.remove("open");
      item.querySelector(".nav-dropdown-toggle")?.setAttribute("aria-expanded", "false");
    });
  });

  const mobileMenuBtn = document.getElementById("mobileMenuBtn");
  const mobileDrawer = document.getElementById("mobileDrawer");

  const closeMobileDrawer = () => {
    if (!mobileMenuBtn || !mobileDrawer) return;
    mobileMenuBtn.classList.remove("is-active");
    mobileMenuBtn.setAttribute("aria-expanded", "false");
    mobileDrawer.hidden = true;
  };

  if (mobileMenuBtn && mobileDrawer) {
    mobileMenuBtn.addEventListener("click", () => {
      const isOpen = !mobileDrawer.hidden;
      mobileDrawer.hidden = isOpen;
      mobileMenuBtn.classList.toggle("is-active", !isOpen);
      mobileMenuBtn.setAttribute("aria-expanded", String(!isOpen));
    });

    mobileDrawer.querySelectorAll("a, button").forEach((el) => {
      el.addEventListener("click", closeMobileDrawer);
    });
  }

  /* Dismiss fallback flash messages */
  document.querySelectorAll(".flash-close").forEach((btn) => {
    btn.addEventListener("click", () => {
      btn.closest(".flash-alert")?.remove();
    });
  });

  /* ----------------------------------------------------------------------
     2. Workflow Team Tabs (Second Section Below Hero)
     ---------------------------------------------------------------------- */
  const tabData = {
    sales: [
      "Send proposals and order forms for instant signature",
      "Track when prospects view and complete contracts",
      "Auto-save signed agreements neatly to cloud folders",
    ],
    hr: [
      "Speed up offer letters, NDAs, and employee onboarding packets",
      "Reuse templates with built-in signer field validation",
      "Keep signed personnel documents organized and audit-ready",
    ],
    ops: [
      "Standardize vendor agreements and procurement sign-offs",
      "Share reusable template links with external partners",
      "Reduce manual follow-ups with automated status reminders",
    ],
    legal: [
      "Maintain tamper-evident audit trails on every agreement",
      "Enforce ESIGN, UETA, and eIDAS compliance standards",
      "Control document access and lock completed records securely",
    ],
  };

  const tabButtons = document.querySelectorAll(".tab-btn");
  const tabChecklist = document.getElementById("tabChecklist");

  if (tabButtons.length && tabChecklist) {
    tabButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.getAttribute("data-tab");
        const items = tabData[key];
        if (!items) return;

        tabButtons.forEach((other) => {
          other.classList.remove("active");
          other.setAttribute("aria-selected", "false");
        });
        btn.classList.add("active");
        btn.setAttribute("aria-selected", "true");

        tabChecklist.innerHTML = items.map((text) => `<li>${text}</li>`).join("");
      });
    });
  }

  /* ----------------------------------------------------------------------
     3. Get a Demo Popup Modal
     ---------------------------------------------------------------------- */
  const demoModal = document.getElementById("demoModal");
  const closeDemoModalBtn = document.getElementById("closeDemoModal");
  const openDemoTriggers = document.querySelectorAll(".open-demo-modal");
  const demoForm = document.getElementById("demoEnquiryForm");
  const demoSuccessState = document.getElementById("demoSuccessState");
  const demoSuccessMessage = document.getElementById("demoSuccessMessage");
  const formGlobalError = document.getElementById("formGlobalError");
  const demoSubmitBtn = document.getElementById("demoSubmitBtn");
  const successDoneBtn = document.getElementById("successDoneBtn");
  const submitAnotherBtn = document.getElementById("submitAnotherBtn");

  let lastFocusedElement = null;

  const openModal = () => {
    if (!demoModal) return;
    lastFocusedElement = document.activeElement;
    demoModal.hidden = false;
    // Force reflow so CSS transition plays smoothly
    void demoModal.offsetWidth;
    demoModal.classList.add("is-open");
    document.body.classList.add("modal-open");

    const firstInput = demoModal.querySelector("input:not([type='hidden']), button");
    if (firstInput && demoForm && !demoForm.hidden) {
      firstInput.focus();
    } else {
      closeDemoModalBtn?.focus();
    }
  };

  const closeModal = () => {
    if (!demoModal) return;
    demoModal.classList.remove("is-open");
    document.body.classList.remove("modal-open");
    window.setTimeout(() => {
      if (!demoModal.classList.contains("is-open")) {
        demoModal.hidden = true;
      }
    }, 200);
    if (lastFocusedElement && typeof lastFocusedElement.focus === "function") {
      lastFocusedElement.focus();
    }
  };

  const resetModalToForm = () => {
    if (!demoForm || !demoSuccessState) return;
    demoSuccessState.hidden = true;
    demoForm.hidden = false;
    clearFormErrors();
  };

  openDemoTriggers.forEach((trigger) => {
    trigger.addEventListener("click", (event) => {
      if (!demoModal) return;
      event.preventDefault();
      openModal();
    });
  });

  closeDemoModalBtn?.addEventListener("click", closeModal);
  successDoneBtn?.addEventListener("click", () => {
    closeModal();
    window.setTimeout(resetModalToForm, 220);
  });
  submitAnotherBtn?.addEventListener("click", () => {
    demoForm?.reset();
    resetModalToForm();
    document.getElementById("id_first_name")?.focus();
  });

  // Close when clicking on the dark backdrop outside the modal dialog
  demoModal?.addEventListener("click", (event) => {
    if (event.target === demoModal) {
      closeModal();
    }
  });

  // Close on Escape key
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && demoModal && !demoModal.hidden) {
      closeModal();
    }
  });

  /* ----------------------------------------------------------------------
     4. Demo Enquiry Form Validation & AJAX Submission to Django Backend
     ---------------------------------------------------------------------- */
  const fieldMap = {
    first_name: "id_first_name",
    last_name: "id_last_name",
    email: "id_email",
    phone: "id_phone",
    country: "id_country",
    potential_users: "id_potential_users",
    message: "id_message",
  };

  const clearFieldError = (fieldName) => {
    const errorEl = demoForm?.querySelector(`[data-error-for="${fieldName}"]`);
    const inputEl = document.getElementById(fieldMap[fieldName]);
    if (errorEl) errorEl.textContent = "";
    if (inputEl) inputEl.classList.remove("is-invalid");
  };

  const setFieldError = (fieldName, message) => {
    const errorEl = demoForm?.querySelector(`[data-error-for="${fieldName}"]`);
    const inputEl = document.getElementById(fieldMap[fieldName]);
    if (errorEl) errorEl.textContent = message;
    if (inputEl) inputEl.classList.add("is-invalid");
  };

  const clearFormErrors = () => {
    Object.keys(fieldMap).forEach(clearFieldError);
    if (formGlobalError) {
      formGlobalError.hidden = true;
      formGlobalError.textContent = "";
    }
  };

  const setSubmitting = (isLoading) => {
    if (!demoSubmitBtn) return;
    const label = demoSubmitBtn.querySelector(".btn-label");
    const spinner = demoSubmitBtn.querySelector(".btn-spinner");
    demoSubmitBtn.disabled = isLoading;
    if (label) label.textContent = isLoading ? "Submitting..." : "Submit";
    if (spinner) spinner.hidden = !isLoading;
  };

  const validateDemoClientSide = () => {
    const errors = {};
    const getVal = (id) => (document.getElementById(id)?.value || "").trim();

    const firstName = getVal("id_first_name");
    const lastName = getVal("id_last_name");
    const email = getVal("id_email");
    const phone = getVal("id_phone");
    const country = getVal("id_country");
    const potentialUsers = getVal("id_potential_users");
    const message = getVal("id_message");

    if (firstName.length < 2) {
      errors.first_name = "First name must be at least 2 characters.";
    }
    if (lastName.length < 2) {
      errors.last_name = "Last name must be at least 2 characters.";
    }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      errors.email = "Please enter a valid work email address.";
    }
    const digitsOnly = phone.replace(/\D/g, "");
    if (!/^[\d\s+\-()]{7,25}$/.test(phone) || digitsOnly.length < 7 || digitsOnly.length > 15) {
      errors.phone = "Please enter a valid phone number (7–15 digits).";
    }
    if (!country) {
      errors.country = "Please select your country.";
    }
    if (!potentialUsers) {
      errors.potential_users = "Please select the number of potential users.";
    }
    if (message.length < 10) {
      errors.message = "Please enter at least 10 characters so we can assist you.";
    }

    return errors;
  };

  if (demoForm) {
    // Clear individual errors as user edits inputs
    Object.entries(fieldMap).forEach(([fieldName, inputId]) => {
      const el = document.getElementById(inputId);
      if (!el) return;
      el.addEventListener("input", () => clearFieldError(fieldName));
      el.addEventListener("change", () => clearFieldError(fieldName));
    });

    demoForm.addEventListener("submit", async (event) => {
      event.preventDefault();
      clearFormErrors();

      const clientErrors = validateDemoClientSide();
      if (Object.keys(clientErrors).length > 0) {
        Object.entries(clientErrors).forEach(([field, msg]) => setFieldError(field, msg));
        if (formGlobalError) {
          formGlobalError.textContent = "Please review the highlighted fields before submitting.";
          formGlobalError.hidden = false;
        }
        return;
      }

      setSubmitting(true);

      try {
        const formData = new FormData(demoForm);
        const csrfToken = formData.get("csrfmiddlewaretoken");

        const response = await fetch(demoForm.action, {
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
          if (demoSuccessMessage && payload.message) {
            demoSuccessMessage.textContent = payload.message;
          }
          demoForm.hidden = true;
          demoForm.reset();
          if (demoSuccessState) demoSuccessState.hidden = false;
          closeDemoModalBtn?.focus();
          return;
        }

        if (payload.errors) {
          Object.entries(payload.errors).forEach(([field, messages]) => {
            if (Array.isArray(messages) && messages.length > 0) {
              setFieldError(field, messages[0]);
            }
          });
        }
        if (formGlobalError) {
          formGlobalError.textContent =
            payload.message || "Unable to submit your enquiry. Please check your entries.";
          formGlobalError.hidden = false;
        }
      } catch (error) {
        if (formGlobalError) {
          formGlobalError.textContent =
            "A network error occurred while submitting your request. Please try again.";
          formGlobalError.hidden = false;
        }
      } finally {
        setSubmitting(false);
      }
    });
  }

  // Re-open modal if a non-JS Django POST returned validation errors or ?demo=1 is present
  const shouldOpenFromQuery = new URLSearchParams(window.location.search).get("demo") === "1";
  if (demoModal && (demoModal.getAttribute("data-open-on-load") === "true" || shouldOpenFromQuery)) {
    openModal();
  }
});
