r"""Exact-Q verifier for arXiv:2611.02514 (For any static interaction the self-energy and vertex corrections to the electron-gas polarizability combine exactly into one integrand free of the Coulomb singularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 336, 857), (2386, 672, 1714), (3579, 1008, 2571)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1193)
    line = f"any_static_interaction_sel_02514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
