import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright

async def scrape_prion_registry():
    """Scrape study listings from prionregistry.org"""

    # Create output directory
    output_dir = Path("04_scrap/prion_registry")
    output_dir.mkdir(exist_ok=True)

    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        # Navigate to the study listing page
        print("Navigating to study listing page...")
        await page.goto("https://prionregistry.org/study-listing")
        await page.wait_for_load_state("networkidle")

        # Extract all study information
        studies = []

        # Wait for content to load
        await page.wait_for_timeout(2000)

        # Save the main page HTML
        main_html = await page.content()
        with open(output_dir / "study_listing_main.html", "w", encoding="utf-8") as f:
            f.write(main_html)
        print(f"Saved main page to {output_dir / 'study_listing_main.html'}")

        # Try to find study links or cards
        # This is a generic approach - we'll extract all links and text content

        # Extract all study links (if they exist)
        study_links = await page.evaluate("""
            () => {
                const links = [];
                document.querySelectorAll('a').forEach(link => {
                    if (link.href.includes('study') || link.href.includes('listing')) {
                        links.push({
                            url: link.href,
                            text: link.innerText.trim()
                        });
                    }
                });
                return links;
            }
        """)

        print(f"Found {len(study_links)} potential study links")

        # Extract all visible text content from the page
        text_content = await page.evaluate("""
            () => {
                return document.body.innerText;
            }
        """)

        with open(output_dir / "study_listing_text.txt", "w", encoding="utf-8") as f:
            f.write(text_content)
        print(f"Saved text content to {output_dir / 'study_listing_text.txt'}")

        # Visit each study link and scrape details
        for idx, link in enumerate(study_links[:10]):  # Limit to first 10 to avoid too many requests
            try:
                print(f"Visiting link {idx + 1}/{min(len(study_links), 10)}: {link['url']}")

                # Create a new page for each link
                detail_page = await browser.new_page()
                await detail_page.goto(link['url'], timeout=30000)
                await detail_page.wait_for_load_state("networkidle")

                # Get the page content
                detail_html = await detail_page.content()
                detail_text = await detail_page.evaluate("() => document.body.innerText")

                # Save individual study pages
                safe_filename = f"study_{idx + 1}"
                with open(output_dir / f"{safe_filename}.html", "w", encoding="utf-8") as f:
                    f.write(detail_html)
                with open(output_dir / f"{safe_filename}.txt", "w", encoding="utf-8") as f:
                    f.write(detail_text)

                print(f"Saved study {idx + 1} details")

                await detail_page.close()
                await asyncio.sleep(1)  # Be polite with rate limiting

            except Exception as e:
                print(f"Error visiting {link['url']}: {str(e)}")

        # Save all links to JSON
        with open(output_dir / "study_links.json", "w", encoding="utf-8") as f:
            json.dump(study_links, f, indent=2, ensure_ascii=False)
        print(f"Saved all study links to {output_dir / 'study_links.json'}")

        await browser.close()

    print(f"\nScraping complete! All files saved to '{output_dir}' folder")

if __name__ == "__main__":
    asyncio.run(scrape_prion_registry())
