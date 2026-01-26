## 2024-07-25 - Icon-Only Button Accessibility

**Learning:** For icon-only buttons and links, relying solely on an `aria-label` is insufficient. While it provides a screen reader-accessible name, sighted users don't receive any benefit. Adding a `title` attribute in tandem provides a helpful tooltip on hover, improving the user experience for everyone.

**Action:** When implementing icon-only interactive elements, always include both an `aria-label` for screen reader users and a `title` attribute for a tooltip to benefit sighted users.