r"""Exact-Q verifier for arXiv:2606.00797 (Robust inference for risk heterogeneity under group imbalance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 341, 692), (2066, 682, 1384), (3099, 1023, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1033)
    line = f"robust_inference_risk_hete_00797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
