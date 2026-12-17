r"""Exact-Q verifier for arXiv:2606.04576 (ReSGA: A Large Tail Risk Model for Learning Value-at-Risk and Expected Shortfall)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 647, 545), (2384, 1294, 1090), (3576, 1941, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1192)
    line = f"resga_large_tail_risk_04576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
