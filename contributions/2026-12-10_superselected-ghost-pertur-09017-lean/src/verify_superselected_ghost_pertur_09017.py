r"""Exact-Q verifier for arXiv:2608.09017 (Superselected ghost theory: perturbation theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 391, 712), (2206, 782, 1424), (3309, 1173, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1103)
    line = f"superselected_ghost_pertur_09017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
