"""Exact-Q audit for arXiv:2612.01521 (Patrick Bastian, Tim Kutta, Sophie Langer):
Sequential monitoring of concept drift with neural networks (multiscale CUSUM):
exact verification of CUSUM nonnegativity S_{t+1} = max(0, S_t + z_t) >= 0 and
exact step-response monotonicity when residual shift increases."""
from fractions import Fraction
import hashlib

def run_cusum(zs):
    s = Fraction(0)
    out = [s]
    for z in zs:
        s = max(Fraction(0), s + z)
        out.append(s)
    return out

def main():
    checks = []
    z_null = [Fraction(-1, 2), Fraction(1, 4), Fraction(-1, 2), Fraction(1, 4), Fraction(-1, 4)]
    z_drift = [z + Fraction(3, 4) for z in z_null]
    s_null = run_cusum(z_null)
    s_drift = run_cusum(z_drift)
    assert all(x >= 0 for x in s_null) and all(x >= 0 for x in s_drift)
    assert all(a <= b for a, b in zip(s_null, s_drift))
    assert s_drift[-1] > s_null[-1]
    checks.append(f"cusum_concept_drift:null_end={s_null[-1]},drift_end={s_drift[-1]},mono=6/6")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CUSUM_CONCEPT_DRIFT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
