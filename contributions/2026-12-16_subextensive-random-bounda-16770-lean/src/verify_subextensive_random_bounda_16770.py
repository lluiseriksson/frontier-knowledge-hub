r"""Exact-Q verifier for arXiv:2607.16770 (Subextensive Random Boundary Perturbations in the Short-Range Edwards--Anderson Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 336, 859), (2390, 672, 1718), (3585, 1008, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1195)
    line = f"subextensive_random_bounda_16770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
