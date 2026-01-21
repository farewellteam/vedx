## 2024-07-22 - Icon-Only Buttons Lack Accessible Names

**Learning:** I've identified a recurring accessibility issue in this codebase: icon-only buttons and links (like the mobile menu and social media icons) are missing `aria-label` and `title` attributes. This makes them unusable for screen reader users and provides no tooltip for sighted users.

**Action:** In the future, I will proactively check for this pattern on any new or existing interactive elements and ensure they have both a descriptive `aria-label` for screen readers and a `title` attribute for tooltips. This small effort significantly improves usability for everyone.
