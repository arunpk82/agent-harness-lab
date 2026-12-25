from __future__ import annotations
import json, time
from pathlib import Path
from .contracts import EventType, RunState, TraceEvent

class TraceRecorder:
    def __init__(self, run_id: str, path: Path | None = None):
        self.run_id=run_id; self.path=path; self.events=[]; self.seq=0
        if path: path.parent.mkdir(parents=True, exist_ok=True)
    def emit(self, typ: EventType, state: RunState, **payload):
        self.seq += 1
        ev=TraceEvent(seq=self.seq, run_id=self.run_id, type=typ, ts_ms=int(time.time()*1000), state=state, payload=payload)
        self.events.append(ev)
        if self.path:
            with self.path.open("a", encoding="utf-8") as f: f.write(ev.model_dump_json()+"\n")
        return ev
