from bs4 import BeautifulSoup
import sys

def test_portfolio_content():
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            html = f.read()
    except FileNotFoundError:
        print("index.html not found")
        return False

    soup = BeautifulSoup(html, 'html.parser')

    # Check for name
    if "Alimi Afeez Olalekan" not in soup.get_text():
        print("Name not found")
        return False

    # Check for sections
    sections = [
        "Why Work With Me",
        "Services",
        "Tools",
        "Skills",
        "Projects",
        "Education",
        "Certifications"
    ]
    for section in sections:
        if section.lower() not in html.lower():
            print(f"Section '{section}' not found")
            return False

    # Check for specific metrics
    metrics = ["15%", "80+", "3,000+", "1,000+"]
    for metric in metrics:
        if metric not in soup.get_text():
            print(f"Metric '{metric}' not found")
            return False

    # Check for contact info
    if "+2348140020576" not in soup.get_text() or "afeezolalekanalimi@gmail.com" not in soup.get_text():
        print("Contact info missing")
        return False

    print("All content tests passed!")
    return True

if __name__ == "__main__":
    if not test_portfolio_content():
        sys.exit(1)
