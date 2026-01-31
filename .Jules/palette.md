## 2024-12-20 - [Ensuring Skip Link Integrity]
**Learning:** "Skip to content" links are vital for keyboard accessibility, but their effectiveness depends on the existence of a valid target ID. Automated verification should always confirm that the link target exists in the DOM.
**Action:** Always verify that `#content` or other skip-link targets exist when implementing skip links.

## 2024-12-20 - [Playwright and sr-only Elements]
**Learning:** Tailwind's `sr-only` class hides elements visually but keeps them in the DOM. Playwright's `is_visible()` might return `True` for these elements even if they are clipped to 1x1 pixels.
**Action:** To verify `sr-only` behavior, test that the element becomes visible (or changes state) specifically when it receives focus.
