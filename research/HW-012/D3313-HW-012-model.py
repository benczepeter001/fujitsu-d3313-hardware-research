"""HW-012: conditional, ideal calculations only; no hardware I/O.
Python standard library; run beside the generated CSV. No measurements inferred.
"""
from pathlib import Path
import csv, itertools, math
out = Path(__file__).parent / "D3313-HW-012-model-scenarios.csv"
rows = []
def add(model, params, result, unit, secondary="", flags=""):
    rows.append([model, params, f"{result:.9g}", unit, secondary, flags])
# Input cap bank ripple, rectangular input current approximation; ideal CCM.
for vin, vo, f, load, ceff in itertools.product((12,19),(1.2,3.3,5),(300e3,500e3,600e3),(3,10),(.1,1,4.7,10,22)):
    d = vo/vin
    dv = load*d*(1-d)/(f*ceff*1e-6)
    irms = load*math.sqrt(d*(1-d))
    add("input_bank",f"Vin={vin} V; Vo={vo} V; f={f/1000:g} kHz; I={load} A; Ceff={ceff} uF",dv,"V_pp",f"Irms={irms:.5g} A","ideal ripple; >Vin is model breakdown, not prediction" if dv>=vin else "ignores ESR ESL source and ripple")
# Candidate R45/R47, R2R2, 3R3 and 22uH, no assumption all go to same outputs.
for vin, vo, f, l, load in itertools.product((12,19),(1.0,1.2,3.3,5),(300e3,500e3,600e3),(.45,.47,2.2,3.3,22),(1,3,10)):
    d=vo/vin; di=vo*(1-d)/(l*1e-6*f)
    add("inductor",f"Vin={vin} V; Vo={vo} V; f={f/1000:g} kHz; L={l} uH; I={load} A",di,"A_pp",f"CCM_min={di/2:.5g} A","CCM not self-consistent" if load<=di/2 else f"ideal Ipeak={load+di/2:.5g} A; no saturation check")
# Bootstrap lower bound, charge only (no driver quiescent current/leakage).
for q,c in itertools.product((5.2,12.2,24),(.01,.047,.1,.22,1)):
    add("bootstrap",f"Qg={q} nC; Ceff={c} uF",q*.001/c,"V_droop","","lower bound; Qg conditional, no refresh/UVLO check")
# Full-charge/discharge RC snubber order-of-magnitude (loss ~C*V^2*f).
for v,c,f in itertools.product((12,19),(100,470,1000,10000,100000,1000000),(300e3,500e3,600e3)):
    add("snubber",f"V_swing={v} V; C={c} pF; f={f/1000:g} kHz",c*1e-12*v*v*f,"W","","complete swing and charge/discharge each cycle only")
# Ideal output transient and simple parallel-bank removal.
for c,i,t in itertools.product((.1,1,4.7,10,22,560,1120),(1,3,10),(1,10,100)):
    dv=i*t/c
    add("output_transient",f"Ceff={c} uF; Istep={i} A; duration={t} us",dv,"V","","constant deficit assumption; large droop model breakdown, ignore ESR/load response")
for n in (2,3,4,5):
    add("parallel_removal",f"equal bank N={n}; remove one",n/(n-1),"ripple_ratio","","no ESL/current redistribution")
for r in (.01,.02,100,1040):
    add("resistive_shunt",f"V=19 V; R={r} ohm",19/r,"A", f"P={361/r:.6g} W","hypothetical linear element, not in-circuit measurement; unrealistic currents source limited")
# Illustrative hiccup average / DMM can miss transient; no waveform inferred.
for run,wait in itertools.product((1,20,100),(94,500,1000)):
    add("retry",f"active={run} ms; wait={wait} ms",run/(run+wait),"duty","","arbitrary duration; actual E1 timer unknown")
assert math.isclose(10*(1.2/19)*(1-1.2/19)/(500e3*10e-6),.1183379501385,rel_tol=1e-9)
assert math.isclose(19**2*1e-12*1000*500e3,.1805)
assert math.isclose(5.2*.001/.1,.052)
assert math.isclose(19/100,.19)
assert len(rows)==180+360+15+36+63+4+4+9
with out.open("w",encoding="utf-8",newline="") as h:
    writer=csv.writer(h,lineterminator="\n")
    writer.writerow(["model","assumptions","value","unit","secondary","limitation"])
    writer.writerows(rows)
print(f"PASS: {len(rows)} conditional rows; 4 numeric anchors; no physical validation")
