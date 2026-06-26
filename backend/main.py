
from fastapi import FastAPI
from pydantic import BaseModel
from math import hypot

app=FastAPI(title="GeoFleet-AI")

class Point(BaseModel):
    x: float
    y: float

class RouteRequest(BaseModel):
    depot: Point
    stops: list[Point]

@app.get("/")
def home():
    return {"project":"GeoFleet-AI"}

@app.post("/optimize")
def optimize(req: RouteRequest):
    remaining=req.stops[:]
    route=[]
    current=req.depot
    dist=0.0
    while remaining:
        nxt=min(remaining,key=lambda p:hypot(p.x-current.x,p.y-current.y))
        dist+=hypot(nxt.x-current.x,nxt.y-current.y)
        route.append({"x":nxt.x,"y":nxt.y})
        current=nxt
        remaining.remove(nxt)
    return {"distance":round(dist,2),"route":route}
