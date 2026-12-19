"""Styling constants for the digital twin Gradio app."""

BLUE = "#0b3d75"
BLUE_DEEP = "#072a54"
YELLOW = "#ffe14a"
YELLOW_SOFT = "#fff3b0"

EXAMPLES = [
    "Hey, tell me a bit about yourself.",
    "What are you working on these days?",
    "What are you really good at?",
    "How can I get in touch?",
]

CSS = """
:root {
  --wa-blue: #0b3d75;
  --wa-blue-deep: #072a54;
  --wa-yellow: #ffe14a;
  --wa-yellow-bubble: #fff3b0;
  --wa-incoming: #e7f3ff;
  --wa-wallpaper: #fff8e4;
  --wa-ink: #1c2430;
  --wa-muted: #5d6b7a;
  --wa-page: #0b3d75;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app {
  background: var(--wa-wallpaper) !important;
  height: 100%;
  margin: 0;
}

/* Full-window chat */
.gradio-container {
  background: var(--wa-wallpaper) !important;
  color: var(--wa-ink) !important;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif !important;
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  height: 100vh !important;
  max-height: 100vh !important;
  margin: 0 !important;
  padding: 0 !important;
  border-radius: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  overflow: hidden !important;
  box-shadow: none !important;
}
.gradio-container .app,
.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap,
.gradio-container .column {
  display: flex !important;
  flex-direction: column !important;
  flex: 1 1 auto !important;
  min-height: 0 !important;
  min-width: 0 !important;
  width: 100% !important;
  max-width: 100% !important;
  height: 100% !important;
  padding: 0 !important;
  margin: 0 !important;
  gap: 0 !important;
  background: transparent !important;
}
.gradio-container .group,
.gradio-container .row,
.gradio-container .form {
  gap: 0 !important;
  padding: 0 !important;
  margin: 0 !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  background: transparent !important;
}
.gradio-container .block {
  flex: 0 0 auto !important;
  border: 0 !important;
  box-shadow: none !important;
  background: transparent !important;
  padding: 0 !important;
  margin: 0 !important;
  border-radius: 0 !important;
}

/* ---------- Contact header ---------- */
.gradio-container .block:has(h1),
.gradio-container .block:has(h1) + .block {
  background: var(--wa-blue) !important;
  color: #ffffff !important;
}
.gradio-container .block:has(h1) {
  position: relative !important;
  overflow: visible !important;
  z-index: 2 !important;
}
.gradio-container .block:has(h1)::before {
  content: "";
  position: absolute;
  left: 16px;
  top: 14px;
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='64' height='64'><circle cx='32' cy='32' r='32' fill='%23ffe14a'/><text x='32' y='41' text-anchor='middle' font-family='Arial' font-size='28' font-weight='700' fill='%23072a54'>H</text></svg>") center / contain no-repeat;
  pointer-events: none;
}
.gradio-container h1 {
  color: #ffffff !important;
  font-size: 18px !important;
  font-weight: 700 !important;
  letter-spacing: 0 !important;
  text-align: left !important;
  margin: 0 !important;
  padding: 14px 16px 0 64px !important;
  line-height: 1.2 !important;
  border: 0 !important;
  min-height: 36px !important;
}
.gradio-container .block:has(h1) + .block p {
  color: #fff6c8 !important;
  font-size: 13px !important;
  margin: 0 !important;
  padding: 2px 16px 12px 64px !important;
  text-align: left !important;
}
.gradio-container .block:has(h1) + .block p::before {
  content: "";
  display: inline-block;
  width: 8px;
  height: 8px;
  margin-right: 6px;
  border-radius: 50%;
  background: var(--wa-yellow);
  box-shadow: 0 0 0 3px rgba(255, 225, 74, 0.25);
  transform: translateY(-1px);
}

/* ---------- Chat wallpaper ---------- */
.gradio-container .block:has(.bubble-wrap) {
  flex: 1 1 auto !important;
  min-height: 0 !important;
  height: auto !important;
  background: var(--wa-wallpaper) !important;
}
.gradio-container .block:has(.bubble-wrap) .wrapper {
  height: 100% !important;
  padding: 0 !important;
  background: transparent !important;
}
.bubble-wrap {
  height: 100% !important;
  background-color: var(--wa-wallpaper) !important;
  background-image:
    radial-gradient(circle at 18px 22px, rgba(21, 120, 212, 0.09) 1.6px, transparent 1.8px),
    radial-gradient(circle at 58px 48px, rgba(255, 225, 74, 0.55) 1.6px, transparent 1.8px) !important;
  background-size: 86px 86px !important;
  padding: 12px 10px 8px !important;
}
.message-row:first-child { padding-top: 0 !important; }

/* ---------- Bubbles: them on the left, you on the right ---------- */
.message-row {
  display: flex !important;
  align-items: flex-end !important;
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  margin: 3px 0 !important;
  width: 100% !important;
  max-width: 100% !important;
}
.user-row { justify-content: flex-end !important; align-self: flex-end !important; }
.bot-row { justify-content: flex-start !important; align-self: flex-start !important; }

.message-row .user,
.message-row .bot {
  width: auto !important;
  max-width: min(72%, 680px) !important;
  border: 0 !important;
  box-shadow: 0 1px 1px rgba(20, 50, 80, 0.12) !important;
  padding: 8px 12px !important;
  font-size: 15px !important;
  line-height: 1.45 !important;
  color: var(--wa-ink) !important;
}
.message-row .message:not(.user):not(.bot) {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 0 !important;
  margin: 0 !important;
  border-radius: 0 !important;
  width: auto !important;
  max-width: 100% !important;
}
.message-row .user {
  background: var(--wa-yellow-bubble) !important;
  color: var(--wa-ink) !important;
  border-radius: 16px 16px 4px 16px !important;
}
.message-row .bot {
  background: var(--wa-incoming) !important;
  color: var(--wa-ink) !important;
  border-radius: 16px 16px 16px 4px !important;
  border-left: 3px solid var(--wa-blue) !important;
}
.message-row .message p,
.message-row .prose,
.message-row .prose p,
.message-row .prose li,
.message-row .prose strong,
.message-row .prose b,
.message-row .prose em,
.message-row .prose h1,
.message-row .prose h2,
.message-row .prose h3,
.message-row .prose h4,
.message-row .prose blockquote,
.user p,
.bot p {
  font-size: 15px !important;
  line-height: 1.45 !important;
  color: var(--wa-ink) !important;
  background: transparent !important;
}
.message-row .message p,
.message-row .prose p,
.user p,
.bot p {
  margin: 0 0 6px !important;
}
.message-row .prose :not(pre) > code {
  background: rgba(21, 120, 212, 0.12) !important;
  color: var(--wa-blue-deep) !important;
  border: 0 !important;
  border-radius: 4px !important;
  padding: 1px 5px !important;
}
.message-row .prose mark {
  background: rgba(21, 120, 212, 0.16) !important;
  color: var(--wa-ink) !important;
}
.message-row .prose p:last-child,
.user p:last-child,
.bot p:last-child { margin-bottom: 0 !important; }
.message a,
.message-row a { color: var(--wa-blue-deep) !important; }

.message-buttons, .message-buttons-left, .message-buttons-right { display: none !important; }

.avatar-container {
  width: 28px !important;
  height: 28px !important;
  border-radius: 50% !important;
  margin: 0 6px 2px !important;
  padding: 0 !important;
  border: 0 !important;
  overflow: hidden !important;
  flex-shrink: 0 !important;
}
.avatar-container img {
  width: 100% !important;
  height: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  border-radius: 50% !important;
  object-fit: cover !important;
  display: block !important;
}
.gradio-container .block:has(.bubble-wrap) .icon-button-wrapper {
  display: none !important;
}

/* ---------- Empty-state suggestions ---------- */
.placeholder-content, .placeholder {
  background: transparent !important;
  color: var(--wa-muted) !important;
  height: 100%;
}
.examples {
  display: flex !important;
  flex-direction: column !important;
  justify-content: flex-end !important;
  align-items: flex-start !important;
  gap: 8px !important;
  background: transparent !important;
  padding: 8px 4px 12px !important;
  margin: 0 !important;
  height: 100%;
}
.example, .examples button {
  background: #ffffff !important;
  color: var(--wa-blue-deep) !important;
  border: 1px solid #f3d56a !important;
  border-radius: 18px !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  text-align: left !important;
  padding: 8px 14px !important;
  min-height: 0 !important;
  width: auto !important;
  max-width: 90% !important;
  display: inline-block !important;
  box-shadow: 0 1px 1px rgba(20, 50, 80, 0.08) !important;
}
.example:hover, .examples button:hover {
  background: var(--wa-yellow) !important;
  color: var(--wa-ink) !important;
  border-color: var(--wa-yellow) !important;
}

/* ---------- Composer ---------- */
.gradio-container .block:has(textarea) {
  background: #f3f7fb !important;
  border-top: 1px solid rgba(21, 120, 212, 0.12) !important;
  padding: 8px 10px 12px !important;
}
.gradio-container .block:has(textarea) .block {
  background: transparent !important;
  border: 0 !important;
  padding: 0 !important;
}
.input-container {
  display: flex !important;
  align-items: flex-end !important;
  gap: 8px !important;
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  padding: 0 !important;
}
textarea, input[type="text"] {
  background: #ffffff !important;
  border: 0 !important;
  border-radius: 22px !important;
  color: var(--wa-ink) !important;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  font-size: 15px !important;
  padding: 11px 16px !important;
  line-height: 1.4 !important;
  min-height: 44px !important;
  box-shadow: 0 1px 2px rgba(20, 50, 80, 0.08) !important;
}
textarea:focus, input[type="text"]:focus {
  outline: none !important;
  box-shadow: 0 0 0 2px rgba(21, 120, 212, 0.35) !important;
}
textarea::placeholder, input::placeholder { color: #8aa0b5 !important; }

button.submit-button,
button.stop-button {
  width: 44px !important;
  height: 44px !important;
  min-width: 44px !important;
  min-height: 44px !important;
  padding: 0 !important;
  border: 0 !important;
  border-radius: 50% !important;
  background: var(--wa-blue) !important;
  color: #ffffff !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  flex: 0 0 44px !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
}
button.submit-button:hover,
button.stop-button:hover { background: var(--wa-blue-deep) !important; }
button.submit-button svg,
button.stop-button svg {
  width: 20px !important;
  height: 20px !important;
  color: #ffffff !important;
  fill: currentColor !important;
}

.gradio-container .wrap.default {
  display: none !important;
}

::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-corner { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(21, 120, 212, 0.35); border-radius: 8px; }

::selection { background: var(--wa-yellow); color: var(--wa-ink); }

@media (max-width: 640px) {
  .gradio-container { max-width: 100% !important; border-radius: 0 !important; }
  .message-row .user, .message-row .bot { max-width: 82% !important; }
}
"""

JS = """
() => {
  const keepTitle = () => {
    if (document.title !== 'Himanshu') document.title = 'Himanshu';
  };
  keepTitle();
  const titleEl = document.querySelector('title');
  if (titleEl) {
    new MutationObserver(keepTitle).observe(titleEl, { childList: true, characterData: true, subtree: true });
  }
  setTimeout(keepTitle, 300);

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) {
      const area = areas[areas.length - 1];
      if (!area.disabled && !area.readOnly) area.focus();
    }
  };
  setTimeout(focusInput, 150);
  setTimeout(focusInput, 500);

  const refocusSoon = () => {
    requestAnimationFrame(focusInput);
    setTimeout(focusInput, 60);
    setTimeout(focusInput, 200);
  };

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey && e.target && e.target.tagName === 'TEXTAREA') {
      refocusSoon();
    }
  }, true);

  document.addEventListener('click', (e) => {
    if (e.target && e.target.closest && e.target.closest('button.submit-button')) {
      refocusSoon();
    }
  }, true);

  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
