"""Reproduce the documentary HW-009 photo fit and scenario calculations.
No hardware, networking, instruments or firmware access; Python stdlib only.
Run from any directory; reads three CSVs next to this file.
"""
from pathlib import Path
import math
import csv

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def close(x, expected, tolerance=0.00006):
    assert abs(float(x) - expected) <= tolerance, (x, expected, tolerance)

def solve(a, b):
    m = [list(row) + [v] for row, v in zip(a, b)]
    for i in range(3):
        p = max(range(i, 3), key=lambda k: abs(m[k][i]))
        m[i], m[p] = m[p], m[i]
        q = m[i][i]
        m[i] = [v/q for v in m[i]]
        for k in range(3):
            if k != i:
                q = m[k][i]
                m[k] = [v - q*w for v, w in zip(m[k], m[i])]
    return [r[3] for r in m]

def photo_fit():
    rows = read("D3313-HW-009-photo-registration.csv")
    fits = [r for r in rows if r["fit_use"] == "FIT"]
    assert len(fits) == 6 and len(rows) == 7
    def xy(r):
        return [float(r["own_P2_x"]), float(r["own_P2_y"]), 1.]
    x = [xy(r) for r in fits]
    a = [[sum(r[i]*r[j] for r in x) for j in range(3)] for i in range(3)]
    def coefs(axis):
        b = [sum(row[i]*float(r[axis]) for row, r in zip(x, fits)) for i in range(3)]
        return solve(a, b)
    u, v = coefs("public_full_x_est"), coefs("public_full_y_est")
    for r in rows:
        pred = [sum(a*b for a,b in zip(w,xy(r))) for w in [u,v]]
        obs = [float(r["public_full_x_est"]),float(r["public_full_y_est"])]
        dist = math.dist(pred,obs)
        close(r["residual_px"],dist,0.0006)
        if r["fit_use"] == "HOLDOUT":
            assert r["record"] == "033"
            print("X01 held-out predicted:", [round(k,2) for k in pred],
                  "approximate residual:", round(dist,2), "reference pixels")
    print("Affine u,v coefficients:", u,v)

def ind_cases():
    rows = read("D3313-HW-009-inductor-scenarios.csv")
    assert len(rows) == 44
    for r in rows:
        vin, vout, L, f = (float(r[k]) for k in ("Vin_V","Vout_V","L_uH","f_kHz"))
        D = vout/vin
        ripple = vout*(1-D)/(L*f/1000)
        thermal = math.sqrt(3.7**2-ripple**2/12)
        sat = 4.71-ripple/2
        bound = min(thermal,sat)
        for k,v in zip(("duty","delta_I_pp_A","thermal_avg_bound_A","sat_avg_bound_A",
                        "conditional_avg_bound_A","conditional_Pout_W","DCR_W_at_bound"),
                       (D,ripple,thermal,sat,bound,bound*vout,0.0396*(bound**2+ripple**2/12))):
            close(r[k],v)
    print("44 theoretical DR125 scenarios: PASS")

def mos_cases():
    rows = read("D3313-HW-009-mosfet-scenarios.csv")
    assert len(rows) == 14
    for r in rows:
        vin,vout,cur = (float(r[k]) for k in ("Vin_V","Vout_V","assumed_I_A"))
        d = vout/vin
        a = cur**2*(d*0.0086+(1-d)*0.0037)
        b = cur**2*(d*0.0037+(1-d)*0.0086)
        for k,v in zip(("duty","Pcond_A_big_LS_W","Pcond_B_big_HS_W","B_minus_A_W"),(d,a,b,b-a)):
            close(r[k],v)
    print("14 hypothetical MOSFET conduction cases: PASS")

if __name__ == "__main__":
    photo_fit()
    ind_cases()
    mos_cases()
    print("PASS: numerical reproduction only; no physical validation.")
