"""C1-C4 for arXiv:2406.07533 Tables I and II (PROTOCOL section 3)."""
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PV = json.load(open(os.path.join(os.path.dirname(HERE), "paper_values.json")))
K = PV["k"]
TOL = 0.15


def table(name):
    T = PV[name]
    chi = {m: T[m]["chi2"] for m in T}
    aic = {m: chi[m] + 2 * K[m] for m in T}
    rows = {}
    for m in T:
        d = round(chi[m] - min(chi.values()), 6)
        a = round(aic[m] - min(aic.values()), 6)
        rows[m] = {"dchi2": d, "printed_dchi2": T[m]["dchi2"], "dchi2_ok": abs(d - T[m]["dchi2"]) <= TOL,
                   "dAIC": a, "printed_dAIC": T[m]["dAIC"], "dAIC_ok": abs(a - T[m]["dAIC"]) <= TOL}
    return {"rows": rows, "chi2_reference": min(chi, key=chi.get), "AIC_reference": min(aic, key=aic.get),
            "outcome": "reproduced" if all(r["dchi2_ok"] and r["dAIC_ok"] for r in rows.values()) else "not reproduced"}


out = {"C1": table("table1_full_SN"), "C2": table("table2_no_local_SN")}
t1, t2 = PV["table1_full_SN"], PV["table2_no_local_SN"]
txt = PV["text"]
d12 = round(t1["LCDM"]["chi2"] - t1["Linear"]["chi2"], 6)
a12 = round(d12 - 2 * (K["Linear"] - K["LCDM"]), 6)
out["C3"] = {"full_LCDM_minus_Linear_dchi2": d12, "printed": txt["LCDM_vs_Linear_full_dchi2"], "dchi2_ok": abs(d12 - txt["LCDM_vs_Linear_full_dchi2"]) <= TOL,
             "full_LCDM_minus_Linear_dAIC": a12, "printed_dAIC": txt["LCDM_vs_Linear_full_dAIC"], "dAIC_ok": abs(a12 - txt["LCDM_vs_Linear_full_dAIC"]) <= TOL,
             "noSN_LCDM_minus_Linear_dchi2": round(t2["LCDM"]["chi2"] - t2["Linear"]["chi2"], 6),
             "noSN_LCDM_minus_Linear_dAIC": round(t2["LCDM"]["chi2"] - t2["Linear"]["chi2"] - 2 * (K["Linear"] - K["LCDM"]), 6),
             "references": {"table1": [out["C1"]["chi2_reference"], out["C1"]["AIC_reference"]], "table2": [out["C2"]["chi2_reference"], out["C2"]["AIC_reference"]]}}
d = txt["dof"]; b = txt["BAO_count"]
out["C4"] = {"BAO": 2 * b["aniso_z"] + b["iso_z"], "BAO_ok": 2 * b["aniso_z"] + b["iso_z"] == b["stated"],
             "dof": d["N_SN"] + d["N_BAO"] + d["N_CMB"] - d["params"], "dof_ok": d["N_SN"] + d["N_BAO"] + d["N_CMB"] - d["params"] == d["stated"],
             "SN_sum_ok": txt["N_SN_DES"] + txt["N_SN_local"] == d["N_SN"]}
out["_script_sha256"] = hashlib.sha256(open(__file__, "rb").read()).hexdigest()
json.dump(out, open(os.path.join(HERE, "out", "c1_c4_tables.json"), "w"), indent=1)
print(out["C1"]["outcome"], out["C2"]["outcome"], out["C3"]["dchi2_ok"], out["C3"]["dAIC_ok"], out["C4"])
