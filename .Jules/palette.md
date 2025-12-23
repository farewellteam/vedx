## 2024-07-22 - Initial Accessibility Audit

**Learning:** During the initial review of `hero-section.html`, I identified a recurring accessibility issue: icon-only interactive elements (like the mobile menu and social media links) are missing `aria-label` attributes. This makes them ambiguous to screen reader users, who rely on these labels to understand the button's purpose.

**Action:** Prioritize adding descriptive `aria-label` attributes to all icon-only buttons and links across the application to ensure they are fully accessible. I will start with the elements identified in the hero section.
