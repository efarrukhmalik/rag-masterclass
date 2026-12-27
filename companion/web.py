"""Read-only browser interface to the fictional Maple Dune handbook."""

from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlencode, urlsplit
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "final"))
from main import run as retrieve_evidence
from questions import cases

SAMPLES = dict(cases)
MODES = {"keyword": "Keyword", "sparse": "Sparse vector", "hybrid": "Hybrid"}
GUIDES = {f"{hour:02}": f"hour{hour:02}" for hour in range(1, 22)}
GUIDES.update({"start-08": "start-here-hour08", "start-15": "start-here-hour15", "final": "final"})
STYLES = (HERE / "style.css").read_bytes()

STATUS_TEXT = {
    "EVIDENCE_ONLY": "Read the passages below and check which parts of the question they support.",
    "NOT_FOUND": "This search found no matching passages in the active handbook.",
    "NEEDS_CLARIFICATION": "Name the specific desk or facility in your question.",
    "HOLD_FOR_REVIEW": "The assistant could not verify the evidence. Check the supplied files.",
    "INVALID_QUERY": "Enter a question of 1 to 500 printable characters.",
}


def read_guide(key):
    folder = GUIDES[key]
    return (ROOT / folder / "README.md").read_text(encoding="utf-8").splitlines()


def layout(title, body):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | RAG Masterclass</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site">
    <div class="wrap site-inner">
      <a href="/" class="brand">RAG Masterclass</a>
      <nav aria-label="Companion">
        <a href="/">Handbook lab</a>
        <a href="/chapters">Chapters</a>
      </nav>
    </div>
  </header>
  <main id="main" class="wrap">{body}</main>
  <footer class="wrap">Farrukh Malik · 21-Hour Mastery Series</footer>
</body>
</html>"""


def show_result(result):
    if result is None:
        return ""
    status = result["status"]
    cards = []
    for hit in result.get("hits", []):
        cards.append(f"""<li class="passage">
          <div class="passage-meta">
            <strong>{escape(hit["source_id"])}</strong>
            <code>{escape(hit["chunk_id"])}</code>
            <span>Score {hit["score"]:.6f}</span>
          </div>
          <p>{escape(hit["text"])}</p>
        </li>""")
    display = '<ol class="passages">' + "".join(cards) + "</ol>" if cards else ""
    context = result.get("context")
    size = f'<p class="muted">Packed evidence: {context["chars"]} characters</p>' if context else ""
    return f"""<section id="results" class="results" aria-labelledby="results-title">
      <h2 id="results-title">Evidence</h2>
      <p><code>{escape(status)}</code> {escape(STATUS_TEXT.get(status, ""))}</p>
      {display}
      {size}
    </section>"""


def lab(query):
    result = None
    question = query.get("q", [""])[0].strip()
    mode = query.get("mode", ["hybrid"])[0]
    limit = query.get("limit", ["2"])[0]
    mode = mode if mode in MODES else "hybrid"
    limit = limit if limit in tuple("12345678") else "2"
    if "q" in query:
        if not question or len(question) > 500 or not question.isprintable():
            result = {"status": "INVALID_QUERY"}
        else:
            inputs = SimpleNamespace(
                question=question, mode=mode, top_k=int(limit),
                action="ask", model="", pin="", review=False,
            )
            try:
                result = retrieve_evidence(inputs)
            except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError, OverflowError):
                result = {"status": "HOLD_FOR_REVIEW"}
    options = "".join(
        f'<option value="{key}"{" selected" if key == mode else ""}>{name}</option>'
        for key, name in MODES.items()
    )
    examples = [
        ("Saturday closing time", "Q01"),
        ("Two-part question", "Q10"),
        ("Unsupported parking fee", "Q09"),
    ]
    links = []
    for label, case in examples:
        params = urlencode({"q": SAMPLES[case], "mode": mode, "limit": limit})
        links.append(f'<li><a href="/?{escape(params)}#results">{label}</a></li>')
    return layout("Handbook lab", f"""
      <div class="intro">
        <p class="eyebrow">Offline practice</p>
        <h1>Maple Dune Handbook Assistant</h1>
        <p>Ask a question about the fictional handbook and compare the passages each search method retrieves.</p>
      </div>
      <div class="lab">
        <section class="panel" aria-labelledby="search-title">
          <h2 id="search-title">Search the handbook</h2>
          <form action="/#results" method="get">
            <label for="question">Question</label>
            <input id="question" name="q" maxlength="500" placeholder="When does the equipment desk close on Saturdays?"
              value="{escape(question[:500])}" required>
            <div class="fields">
              <div><label for="mode">Search method</label><select id="mode" name="mode">{options}</select></div>
              <div><label for="limit">Passages</label><input type="number" id="limit" name="limit" min="1" max="8" value="{limit}" required></div>
              <button type="submit">Find evidence</button>
            </div>
          </form>
        </section>
        <aside class="panel">
          <h2>Try a question</h2>
          <ul class="sample-links">{"".join(links)}</ul>
        </aside>
      </div>
      {show_result(result)}
    """)


def chapter_list():
    items = []
    for hour in range(1, 22):
        key = f"{hour:02}"
        title = read_guide(key)[0].split(" • ", 1)[-1]
        items.append(f'<li><a href="/chapter/{key}"><span>{key}</span>{escape(title)}</a></li>')
    return layout("Chapters", f"""
      <div class="intro">
        <h1>Chapters</h1>
        <p>Each checkpoint includes the files and commands for that hour.</p>
      </div>
      <ol class="chapter-list">{"".join(items)}</ol>
      <div class="panel shortcuts">
        <h2>Jump into a checkpoint</h2>
        <ul class="sample-links">
          <li><a href="/chapter/start-08">Start at Hour 08</a></li>
          <li><a href="/chapter/start-15">Start at Hour 15</a></li>
          <li><a href="/chapter/final">Final assistant and tests</a></li>
        </ul>
      </div>
    """)


def chapter(key):
    lines = read_guide(key)
    title = lines[0].removeprefix("# ")
    body = []
    for block in "\n".join(lines[1:]).strip().split("\n\n"):
        tag = "pre" if block.startswith("    ") else "p"
        block = "\n".join(line.removeprefix("    ") for line in block.splitlines())
        body.append(f"<{tag}>{escape(block)}</{tag}>")
    evidence = '<p><a href="/hour01-evidence">Open the Hour 01 evidence log</a></p>' if key == "01" else ""
    return layout(title, f"""
      <div class="intro">
        <a href="/chapters">← All chapters</a>
        <h1>{escape(title)}</h1>
        <p>Folder <code>{GUIDES[key]}/</code></p>
      </div>
      <article class="panel guide">{"".join(body)}{evidence}</article>
    """)


class CompanionHandler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def respond(self, status, content_type, body):
        payload = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("Content-Security-Policy",
                         "default-src 'none'; style-src 'self'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(payload)

    def do_GET(self):
        if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
            return self.respond(403, "text/plain", "Use the local address printed in the terminal.")
        if len(self.path) > 8000 or not self.path.startswith("/") or self.path.startswith("//"):
            return self.respond(400, "text/plain", "Invalid address.")
        url = urlsplit(self.path)
        if url.path == "/":
            try:
                query = parse_qs(url.query, keep_blank_values=True, max_num_fields=10)
            except ValueError:
                return self.respond(400, "text/plain", "Invalid search parameters.")
            return self.respond(200, "text/html", lab(query))
        if url.path == "/style.css":
            return self.respond(200, "text/css", STYLES)
        if url.path == "/chapters":
            return self.respond(200, "text/html", chapter_list())
        if url.path.startswith("/chapter/"):
            key = url.path.removeprefix("/chapter/")
            if key in GUIDES:
                return self.respond(200, "text/html", chapter(key))
        if url.path == "/hour01-evidence":
            evidence = (ROOT / "hour01" / "hour01_evidence_log.txt").read_text(encoding="utf-8")
            return self.respond(200, "text/html", layout("Hour 01 evidence log", f"""
              <div class="intro"><a href="/chapter/01">← Hour 01</a><h1>Hour 01 evidence log</h1></div>
              <pre class="panel">{escape(evidence)}</pre>
            """))
        return self.respond(404, "text/plain", "Page not found.")

    def log_message(self, format, *args):
        pass


def create_server(port=0):
    return ThreadingHTTPServer(("127.0.0.1", port), CompanionHandler)
