"""Small supporting numbers quoted in the revised SCS paper. Writes out/extra.json."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
t = pd.read_csv(HERE.parent / "src/scs/data/tasks.csv")
X = t[["x", "y", "z"]].to_numpy()
a, b = np.array([-0.0767, 0.2073, 0.1788]), np.array([0.0628, 0.0305, 0.0612])
R, PSI, K = X @ (a - b), -0.0969, 6.71
w, f = t.workforce_share.to_numpy(), t.female_share.to_numpy()


def exposure(psi):
    s = R < psi
    return {"psi": round(float(psi), 4), "tasks": int(s.sum()),
            "workers_m": round(4.2 * w[s].sum(), 3), "women_m": round(4.2 * (w * f)[s].sum(), 3)}


cA, cL = np.exp(1.5604 + X @ a), np.exp(1.4636 + X @ b)
out = {
    "crew_m": {m: exposure(PSI + np.log(m / 10.5)) for m in (4, 6, 7, 8, 9, 10.5, 12)},
    "residual_value_10pct": exposure(PSI - np.log((9.81 - 0.1 * K) / 9.81)),
    "duty_exemption": exposure(PSI + 0.1075), "bess": exposure(PSI + 0.0248),
    "surcharge": exposure(PSI - 0.0593), "utilisation_1.25": exposure(PSI - np.log((9.81 - K + K / 1.25) / 9.81)),
    "implied_capital_usd": K * 18200,
    "multiplier_logs": {"small_to_medium": -np.log(1.18), "small_to_large": np.log(0.86 / 1.18)},
    "fall_needed_delta1": 1 - b[1] / a[1], "fall_needed_delta2": 1 - b[2] / a[2],
    "task_cost_ranges": {"cA": [cA.min(), cA.max(), cA.mean(), cA.std(ddof=1)],
                         "cL": [cL.min(), cL.max(), cL.mean(), cL.std(ddof=1)]},
    "cL_2023_scale": float(np.exp(-0.3075)),
}
(HERE / "out/extra.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, default=float))
