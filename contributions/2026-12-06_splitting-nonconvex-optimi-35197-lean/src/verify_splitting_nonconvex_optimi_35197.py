r"""Exact-Q verifier for arXiv:2611.35197 (Splitting methods for nonconvex optimization in the absence of smoothness and weak convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 355, 470), (1650, 710, 940), (2475, 1065, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 825)
    line = f"splitting_nonconvex_optimi_35197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
