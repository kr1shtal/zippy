document.addEventListener("click", async (event) => {
  const btn = event.target.closest("[data-copy]");
  if (!btn) return;

  const text = btn.dataset.copy;
  const originalText = btn.textContent;

  try {
    await navigator.clipboard.writeText(text);
    btn.textContent = "Copied!";
    setTimeout(() => {
      btn.textContent = originalText;
    }, 1800);
  } catch (err) {
    console.error("Copy failed:", err);
  }
});
