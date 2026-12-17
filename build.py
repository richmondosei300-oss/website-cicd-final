from pathlib import Path
import markdown

def render(text):
    return markdown.markdown(text)

if __name__ == "__main__":
    Path("site").mkdir(exist_ok=True)
    text = Path("content.md").read_text()
    Path("site/index.html").write_text(render(text))
    print("Website build complete")