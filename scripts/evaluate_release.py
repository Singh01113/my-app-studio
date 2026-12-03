"""Compare top-three and top-four evidence using retained snapshots in isolation."""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
# pylint: disable=wrong-import-position
from app.knowledge import corpus, generation
from app.knowledge.service import (
    KnowledgeService,
)
from scripts.evaluate_knowledge import (
    QUESTIONS,
)

ADDITIONAL_QUESTIONS = [
    "How should I verify a suspicious message without following its link?",
    "Are SMS codes as phishing resistant as security keys?",
    "Does MFA stop every phishing attack?",
    "How can I avoid reusing passwords?",
    "How do I bake a chocolate cake?",
]


def evaluate(service, question):
    """Capture actual rankings and answers, not a document-hit accuracy score."""
    rows = service.store.retrieve(service.embedder.encode(question))
    before = [
        {key: value for key, value in row.items() if key != "metadata"}
        for row in rows
        if row["score"] >= 0.28 and rows[0]["score"] >= 0.35
    ]
    after = service.answer(question)
    if after["evidence"]:
        generation.request_body(question, after["evidence"], generation.DEFAULT_MODEL)
    return {"question": question, "before_top3_evidence": before, "after": after}


def main():
    """Never use a production database or make generation calls."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshots", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    os.environ["RAG_GENERATION_ENABLED"] = "0"
    with tempfile.TemporaryDirectory() as directory:
        service = KnowledgeService(Path(directory) / "knowledge.sqlite3")
        documents = [
            corpus.extract(source, (args.snapshots / f"{key}.html").read_text())
            for key, source in corpus.SOURCES.items()
        ]
        first = [
            service.store.import_document(doc, service.embedder) for doc in documents
        ]
        results = [evaluate(service, q) for q in QUESTIONS + ADDITIONAL_QUESTIONS]
        repeat = [
            service.store.import_document(doc, service.embedder) for doc in documents
        ]
        report = {
            "checked_at": datetime.now(timezone.utc).isoformat(),
            "method": "Same real pinned MiniLM model, retained CISA/NIST snapshots, "
            "isolated SQLite. Original top-3 versus top-4; unchanged cosine ranking "
            "and thresholds. Generation forced off. Raw before neighbors are not "
            "answers for guarded unsupported questions. Additional questions were "
            "chosen after corpus inspection, not a blinded evaluation.",
            "first_import": first,
            "repeat_import": repeat,
            "sources": service.store.sources(),
            "results": results,
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Saved {len(results)} actual comparisons to {args.output}")


if __name__ == "__main__":
    main()
