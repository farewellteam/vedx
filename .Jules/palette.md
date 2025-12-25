## 2024-07-22 - Non-Semantic Clickable Elements

**Learning:** Discovered that a `div` with a `cursor-pointer` class was used as a logo link. While visually interactive, it was inaccessible to keyboard users and screen readers. This highlights the importance of using semantic HTML (`<a>` for links, `<button>` for actions) for core interactive elements.

**Action:** In the future, I will explicitly check for non-semantic clickable elements (like `div`s or `span`s with click handlers) and convert them to their appropriate semantic counterparts to ensure accessibility.
