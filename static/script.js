/**
 * College FAQ Helper - small UI enhancements.
 * - Fills the question input when a suggestion chip is clicked.
 * - Shows a loading indicator on submit.
 * - Provides basic client-side validation and character count.
 */

(function () {
  "use strict";

  const form = document.getElementById("ask-form");
  const input = document.getElementById("question");
  const askBtn = document.getElementById("ask-btn");
  const charCurrent = document.getElementById("char-current");
  const formError = document.getElementById("form-error");
  const loadingMessage = document.getElementById("loading-message");
  const chatArea = document.getElementById("chat-area");
  const suggestions = document.getElementById("suggestions");

  if (!form || !input) return;

  const MAX_LEN = 300;

  function updateCharCount() {
    const len = input.value.length;
    if (charCurrent) charCurrent.textContent = String(len);

    const counter = document.getElementById("char-count");
    if (!counter) return;
    counter.classList.toggle("near-limit", len > 240 && len < MAX_LEN);
    counter.classList.toggle("at-limit", len >= MAX_LEN);
  }

  function setError(message) {
    if (formError) formError.textContent = message || "";
  }

  function showLoading() {
    if (loadingMessage) {
      loadingMessage.classList.add("is-visible");
      loadingMessage.setAttribute("aria-hidden", "false");
    }
    if (askBtn) {
      askBtn.disabled = true;
      askBtn.querySelector(".btn-text").textContent = "Asking...";
    }
    // Scroll to the loading indicator so the user sees feedback.
    if (chatArea) {
      requestAnimationFrame(function () {
        chatArea.scrollTop = chatArea.scrollHeight;
      });
    }
  }

  // Character counter
  input.addEventListener("input", function () {
    updateCharCount();
    if (formError && formError.textContent) setError("");
  });
  updateCharCount();

  // Suggestion chips
  if (suggestions) {
    suggestions.addEventListener("click", function (event) {
      const btn = event.target.closest(".suggestion-chip");
      if (!btn) return;
      const question = btn.getAttribute("data-question") || btn.textContent || "";
      input.value = question.trim();
      updateCharCount();
      setError("");
      input.focus();
      // Submit automatically for convenience.
      if (input.value.trim()) {
        form.requestSubmit ? form.requestSubmit() : form.submit();
      }
    });
  }

  // Submit handling
  form.addEventListener("submit", function (event) {
    const value = input.value.trim();

    if (!value) {
      event.preventDefault();
      setError("Please enter a question so I can help.");
      input.focus();
      return;
    }

    if (value.length > MAX_LEN) {
      event.preventDefault();
      setError("Please keep your question under 300 characters.");
      input.focus();
      return;
    }

    setError("");
    showLoading();
  });

  // If the page loaded with an answer, scroll chat to bottom so the answer is visible.
  window.addEventListener("load", function () {
    if (!chatArea) return;
    const messages = chatArea.querySelectorAll(".message:not(.loading-message)");
    if (messages.length > 1) {
      chatArea.scrollTop = chatArea.scrollHeight;
    }
  });
})();
