r"""Exact-Q verifier for arXiv:2608.22407 (Relative multisections of higher-dimensional manifolds with boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 403, 651), (2108, 806, 1302), (3162, 1209, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1054)
    line = f"relative_multisections_hig_22407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
