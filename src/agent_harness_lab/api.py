from __future__ import annotations
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .contracts import TaskFixture, RunConfig
from .harness import Harness
from .experiments import run_matrix,summarize
from .tasks import load_tasks

ROOT=Path(__file__).resolve().parents[2]
app=FastAPI(title="Agent Harness Lab",version="0.1.0")
h=Harness(ROOT/"evidence")
TASKS=load_tasks(ROOT/"data/tasks/tasks.json")
RUNS={}
class RunRequest(BaseModel): task_id:str; config:RunConfig
class MatrixRequest(BaseModel): approaches:list[str]=["fixed","single_agent"]; repeats:int=1
@app.get("/api/tasks")
def tasks(): return [t.model_dump() for t in TASKS]
@app.post("/api/runs")
def run(req:RunRequest):
    t=next((x for x in TASKS if x.id==req.task_id),None)
    if not t: raise HTTPException(404,"task not found")
    r=h.run(t,req.config); RUNS[r.run_id]=r; return r
@app.get("/api/runs/{run_id}")
def get_run(run_id:str):
    if run_id in RUNS:return RUNS[run_id]
    p=ROOT/"evidence"/f"{run_id}.summary.json"
    if not p.exists(): raise HTTPException(404,"run not found")
    import json; return json.loads(p.read_text())
@app.post("/api/experiments/matrix")
def matrix(req:MatrixRequest):
    cfgs=[RunConfig(approach=a) for a in req.approaches]
    rows=run_matrix(h,TASKS,cfgs,req.repeats); return {"rows":rows,"summary":summarize(rows)}
@app.get("/api/gates")
def gates():
    import json
    p=ROOT/"evidence"/"gate_report.json"
    return json.loads(p.read_text()) if p.exists() else {"status":"not_run"}
app.mount("/",StaticFiles(directory=ROOT/"ui",html=True),name="ui")
