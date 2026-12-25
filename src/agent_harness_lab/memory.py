from __future__ import annotations
class MemoryAdapter:
    def read_context(self, namespace:str)->list[dict]: raise NotImplementedError
    def write_memory(self, namespace:str, item:dict)->None: raise NotImplementedError
    def reset_namespace(self, namespace:str)->None: raise NotImplementedError
class LocalMemory(MemoryAdapter):
    def __init__(self): self.data={}
    def read_context(self,namespace): return list(self.data.get(namespace,[]))
    def write_memory(self,namespace,item): self.data.setdefault(namespace,[]).append(item)
    def reset_namespace(self,namespace): self.data.pop(namespace,None)
