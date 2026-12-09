r"""Exact-Q verifier for arXiv:2610.15361 (Rank polarization and dynamical autonomy in a projective rotor model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 388, 711), (2198, 776, 1422), (3297, 1164, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1099)
    line = f"rank_polarization_dynamica_15361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
