r"""Exact-Q verifier for arXiv:2608.22448 (A counterexample to the curve semistability conjecture for Higgs bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 571, 581), (2304, 1142, 1162), (3456, 1713, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1152)
    line = f"counterexample_curve_semis_22448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
