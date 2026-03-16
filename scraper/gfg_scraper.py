import requests
from bs4 import BeautifulSoup


def scrape_gfg_article(url):

    try:
        headers = {                                 #Many websites block requests from bots, we pretend to be a browser.    
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=10)       #sends an HTTP request to the site and retrieves the HTML content of the page. The timeout parameter ensures that the request doesn't hang indefinitely.

        if response.status_code != 200:                 #Checks if the request was successful (status code 200). If not, it prints an error message and returns None.
            print("Failed:", url)
            return None

        soup = BeautifulSoup(response.text, "html.parser")                 #HTML page becomes a navigable tree.

        # Title
        title_tag = (                                       #This finds the article title.
            soup.find("h1")
            or soup.find("h1", class_="entry-title")
        )

        if not title_tag:
            print("Title not found:", url)
            return None

        title = title_tag.get_text(strip=True)                  #This removes HTML and whitespace.

        # Try multiple containers (GFG uses different layouts)
        article = (                                             #GeeksforGeeks pages use different HTML layouts, so we check multiple containers.
            soup.find("div", class_="text")
            or soup.find("div", class_="entry-content")
            or soup.find("article")
            or soup.find("div", {"itemprop": "articleBody"})
        )
    
        if not article:                                               #Check if content exists
            print("Content not found:", url)
            return None

        paragraphs = article.find_all("p")                              #This collects all <p> elements.

        content = " ".join([p.get_text(strip=True) for p in paragraphs])        #This converts multiple paragraphs into one large text block.

        # Code blocks
        code_blocks = article.find_all("pre")                       #Ectract code Examples

        code_examples = [c.get_text(strip=True) for c in code_blocks]       #Now code snippets are stored as text.

        return {
            "title": title,
            "content": content,
            "code_examples": code_examples,
            "source": url
        }

    except Exception as e:
        print("Error scraping:", url, e)
        return None