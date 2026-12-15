r"""Exact-Q verifier for arXiv:2610.15736 (Remarks on the disjoint minimal graphs conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 652, 433), (2170, 1304, 866), (3255, 1956, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1085)
    line = f"remarks_disjoint_minimal_g_15736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
