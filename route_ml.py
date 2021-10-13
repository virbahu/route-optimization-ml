import numpy as np
class RoutePredictor:
    def __init__(s): s.patterns={}
    def learn(s,historical_routes):
        for route in historical_routes:
            key=f"{route['day_of_week']}_{route['zone']}"
            if key not in s.patterns: s.patterns[key]=[]
            s.patterns[key].append({"n_stops":route["n_stops"],"avg_time":route["avg_service_min"],"total_dist":route["total_km"]})
    def predict(s,day_of_week,zone,n_stops):
        key=f"{day_of_week}_{zone}"
        if key not in s.patterns: return {"est_time_min":n_stops*8,"est_dist_km":n_stops*5}
        hist=s.patterns[key]
        avg_time_per_stop=np.mean([h["avg_time"] for h in hist])
        avg_dist_per_stop=np.mean([h["total_dist"]/max(h["n_stops"],1) for h in hist])
        return {"est_time_min":round(n_stops*avg_time_per_stop,0),"est_dist_km":round(n_stops*avg_dist_per_stop,1)}
    def optimize_sequence(s,stops,coords):
        n=len(stops); route=[0]; remaining=list(range(1,n))
        while remaining:
            last=route[-1]; best=min(remaining,key=lambda j:np.linalg.norm(coords[last]-coords[j]))
            route.append(best); remaining.remove(best)
        route.append(0)
        return route
if __name__=="__main__":
    rng=np.random.default_rng(42)
    hist=[{"day_of_week":"Mon","zone":"North","n_stops":s,"avg_service_min":rng.normal(7,1),"total_km":s*rng.normal(4,0.5)} for s in rng.integers(5,15,50)]
    rp=RoutePredictor(); rp.learn(hist)
    print(rp.predict("Mon","North",12))
