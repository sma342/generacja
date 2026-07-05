from pathlib import Path
import json
from jinja2 import Environment, FileSystemLoader


ROOT = Path(__file__).resolve().parent
INTERFACE_PATH = ROOT / "interface.json"
TEMPLATE_PATH = ROOT / "templates"
OUTPUT_PATH = ROOT / "generated" / "message.py"


def main() -> None:
    schema = json.loads(INTERFACE_PATH.read_text(encoding="utf-8"))
    env = Environment(loader=FileSystemLoader(str(TEMPLATE_PATH)), keep_trailing_newline=True)
    template = env.get_template("message.py.j2")
    rendered = template.render(schema=schema)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(rendered + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
