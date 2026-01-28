
import os
import asyncio
from playwright.async_api import async_playwright, expect

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        # Load the local HTML file
        file_path = os.path.abspath('hero-section.html')
        await page.goto(f'file://{file_path}')

        # Define the social media links and their expected attributes
        social_links = {
            "Twitter": "Visit our Twitter",
            "LinkedIn": "Visit our LinkedIn",
            "Github": "Visit our Github"
        }

        # Locate the footer
        footer = page.locator("#footer-main")
        await footer.scroll_into_view_if_needed()

        # Verify each link
        for title, aria_label in social_links.items():
            link = footer.locator(f'a[title="{title}"]')
            await expect(link).to_have_attribute("aria-label", aria_label)
            print(f"Verified: {title} link has correct aria-label.")

        # Take a screenshot of the footer
        screenshot_path = "verification/footer_screenshot.png"
        await footer.screenshot(path=screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
