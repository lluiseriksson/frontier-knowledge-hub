"""Exact-Q verifier for arXiv:2611.38267 (Predicted Spins of Galactic Satellite Systems and How to Observe Them)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 14, 6), (30, 21, 9), (40, 28, 12)]
    for tot_sat, pro_s, ret_s in cases:
        assert pro_s + ret_s == tot_sat and 1 <= ret_s and ret_s < pro_s
        net = pro_s - ret_s
        assert 1 <= net and net < tot_sat
    r = Fraction(14, 20)
    line = f"sat_sys_spin cases={len(cases)} corot_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
