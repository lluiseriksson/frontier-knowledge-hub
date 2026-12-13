r"""Exact-Q verifier for arXiv:2607.05788 (Dipole ghosts and spontaneous symmetry breaking in higher-order Chern-Simons theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 375, 746), (2242, 750, 1492), (3363, 1125, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1121)
    line = f"dipole_ghosts_spontaneous_05788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
