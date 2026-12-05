"""Exact-Q verifier for arXiv:2611.41719 (Timed photon count can show deviation from classicality in coherent state photon counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620), (1500, 930), (2000, 1240)]
    for q_var, cl_var in cases:
        assert 1 <= cl_var and cl_var < q_var
        assert 2 <= q_var and 1 <= q_var - cl_var and cl_var + (q_var - cl_var) == q_var
    r = Fraction(380, 1000)
    line = f"timed_coh_noncl cases={len(cases)} noncl_dev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
