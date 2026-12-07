#!/usr/bin/env python3
"""Estimate the weighted C:N ratio of a two-material blend."""
import argparse,json

def calculate(carbon_mass,carbon_ratio,nitrogen_mass,nitrogen_ratio):
    if min(carbon_mass,carbon_ratio,nitrogen_mass,nitrogen_ratio)<=0: raise ValueError("All masses and ratios must be positive.")
    c=carbon_mass*carbon_ratio; n=nitrogen_mass*nitrogen_ratio
    return {"carbon_units":c,"nitrogen_units":n,"cn_ratio":c/n,"carbon_fraction":c/(c+n)}

def main():
    p=argparse.ArgumentParser(description="Compost blend C:N estimator")
    for k,v in [("carbon_mass",12),("carbon_ratio",60),("nitrogen_mass",8),("nitrogen_ratio",2)]: p.add_argument("--"+k,type=float,default=v)
    p.add_argument("--self-test",action="store_true"); a=p.parse_args()
    try:
        if a.self_test: assert calculate(12,60,8,2)["cn_ratio"]==45; print("Self-test passed."); return
        print(json.dumps(calculate(a.carbon_mass,a.carbon_ratio,a.nitrogen_mass,a.nitrogen_ratio),indent=2))
    except ValueError as e: p.error(str(e))
if __name__=="__main__": main()
