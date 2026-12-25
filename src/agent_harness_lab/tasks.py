from __future__ import annotations
import json
from pathlib import Path
from .contracts import TaskFixture

def load_tasks(path:Path|str)->list[TaskFixture]:
    p=Path(path); return [TaskFixture.model_validate(x) for x in json.loads(p.read_text())]
