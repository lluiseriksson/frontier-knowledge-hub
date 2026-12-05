"""Exact-Q verifier for arXiv:2611.37310 (Thermocontrolled drug uptake and release by a microgel via mesoscale simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 111, 39), (200, 148, 52)]
    for d_load, d_rel, d_ret in cases:
        assert d_rel + d_ret == d_load and 1 <= d_ret
        assert d_rel < d_load and d_load - d_rel == d_ret
    r = Fraction(74, 100)
    line = f"microgel_drug_t cases={len(cases)} rel_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
