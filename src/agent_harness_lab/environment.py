from __future__ import annotations
import copy, hashlib, json
from dataclasses import dataclass, field

DEFAULT_STATE={
 "accounts":{"A100":{"name":"Ada","tier":"gold","status":"active"},"A200":{"name":"Linus","tier":"standard","status":"active"}},
 "cases":{}, "idempotency":{}, "audit":[]
}

def state_hash(state: dict)->str:
    return hashlib.sha256(json.dumps(state,sort_keys=True,separators=(",",":")).encode()).hexdigest()

@dataclass
class SyntheticEnvironment:
    state: dict = field(default_factory=lambda: copy.deepcopy(DEFAULT_STATE))
    initial: dict = field(default_factory=lambda: copy.deepcopy(DEFAULT_STATE))
    checkpoints: dict = field(default_factory=dict)
    def reset(self): self.state=copy.deepcopy(self.initial)
    def snapshot(self): return copy.deepcopy(self.state)
    def checkpoint(self, cid:str): self.checkpoints[cid]=self.snapshot(); return cid
    def restore(self,cid:str): self.state=copy.deepcopy(self.checkpoints[cid])
