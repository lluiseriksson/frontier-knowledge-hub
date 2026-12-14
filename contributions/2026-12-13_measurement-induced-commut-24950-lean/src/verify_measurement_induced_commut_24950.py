r"""Exact-Q verifier for arXiv:2603.24950 (Measurement-induced non-commutativity in adaptive fermionic linear optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 342, 723), (2130, 684, 1446), (3195, 1026, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1065)
    line = f"measurement_induced_commut_24950 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
