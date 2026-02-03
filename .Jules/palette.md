## 2025-01-24 - Shape-Aware Focus Indicators
**Learning:** Hardcoding a `border-radius` in a global `:focus-visible` rule (e.g., `* { border-radius: 4px; }`) can cause visual regressions by forcing circular elements (like social icons) to snap to a rectangular shape when focused.
**Action:** Use only `outline` and `outline-offset` for global focus styles to allow the browser to naturally follow the element's existing shape, or avoid overriding `border-radius` unless specifically needed for a consistent rectangular component.
