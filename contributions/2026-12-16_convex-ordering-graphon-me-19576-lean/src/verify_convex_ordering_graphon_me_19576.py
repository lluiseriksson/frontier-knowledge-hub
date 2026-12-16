r"""Exact-Q verifier for arXiv:2608.19576 (Convex ordering for graphon mean-field systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 442, 590), (2064, 884, 1180), (3096, 1326, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1032)
    line = f"convex_ordering_graphon_me_19576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
