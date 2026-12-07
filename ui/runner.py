"""The only UI module that calls the research pipeline."""

from datetime import datetime

from ui.components import STAGES, new_status
from ui.sources import SourceTracker


def execute(topic: str, on_update, documents: dict = None) -> dict:
    """
    Run pipeline.run_research_pipeline and record what happens.
    on_update(run) is called after each real event so the page can redraw.
    """
    documents = documents or {"text": "", "names": [], "warnings": []}
    run = {
        "topic": topic,
        "documents": documents["names"],
        "doc_warnings": documents["warnings"],
        "created": datetime.now().isoformat(timespec="seconds"),
        "status": new_status(),
        "activity": [],
        "result": {},
        "references": [],
        "warnings": [],
    }
    tracker = SourceTracker()
    activity_text = {key: text for key, _, text in STAGES}
    stage_names = {key: name for key, name, _ in STAGES}

    def log(text):
        run["activity"].append([datetime.now().strftime("%H:%M:%S"), text])

    def refresh():
        run["references"] = tracker.references(run["result"].get("report", ""))
        run["warnings"] = tracker.warnings
        on_update(run)

    def on_event(kind, data):
        if kind == "stage_start":
            run["status"][data] = "running"
            log(activity_text[data])

        elif kind == "stage_done":
            key, output = data
            run["status"][key] = "done"
            run["result"][key] = output
            log(f"{stage_names[key]} completed")

        elif kind == "source_read":
            url, ok, text = data
            tracker.mark_read(url, ok, text)
            log(f"{'Read page' if ok else 'Could not read'}: {url}")

        elif kind == "message":
            tracker.add(data)

            for call in getattr(data, "tool_calls", None) or []:
                args = call["args"]
                if call["name"] == "web_search":
                    log(f"Searching: {args.get('query', '')}")
                elif call["name"] == "scrape_url":
                    log(f"Reading: {args.get('url', '')}")

            if data.type == "tool":
                failed = str(data.text).startswith(
                    ("Search error:", "Website error:", "Scraping error:")
                )
                log(f"{data.name} {'reported an error' if failed else 'returned results'}")

        refresh()

    log("Research started")

    try:
        # Imported here so a missing key or package is shown on the page
        from pipeline import run_research_pipeline

        run["result"] = run_research_pipeline(
            topic, on_event=on_event, documents=documents["text"]
        )
    except Exception as e:
        run["result"]["error"] = f"{type(e).__name__}: {e}"

    if "error" in run["result"]:
        for key, state in run["status"].items():
            if state == "running":
                run["status"][key] = "failed"
        log("Research stopped because of an error")
    else:
        log("Research completed")

    refresh()
    return run